#!/usr/bin/python3
"""Запись демо-ролика SAVIARDE из QEMU: кадры (screendump png) + звук (wav audiodev)."""
import json, os, socket, subprocess, sys, threading, time
import vm

OUT = '/srv/saviarde/rec'
os.makedirs(OUT + '/frames', exist_ok=True)
for f in os.listdir(OUT + '/frames'):
    os.remove(os.path.join(OUT + '/frames', f))
stop = threading.Event()
frames = []   # (t, path)


class Q:
    def __init__(self):
        self.s = socket.socket(socket.AF_UNIX); self.s.connect(vm.SOCK); self.f = self.s.makefile('rw')
        self.f.readline(); self.cmd('qmp_capabilities')

    def cmd(self, ex, **a):
        self.f.write(json.dumps({'execute': ex, 'arguments': a} if a else {'execute': ex}) + '\n'); self.f.flush()
        while True:
            l = json.loads(self.f.readline())
            if 'return' in l or 'error' in l:
                return l


LOCK = threading.Lock()
QC = None


def qmp_shared(cmds):
    out = []
    with LOCK:
        for c in cmds:
            out.append(QC.cmd(c['execute'], **c.get('arguments', {})))
    return out


import queue
CONVQ = queue.Queue()


def converter():
    from PIL import Image
    while True:
        item = CONVQ.get()
        if item is None:
            return
        src, dst = item
        try:
            Image.open(src).convert('RGB').save(dst, quality=88)
        finally:
            os.remove(src)


def grabber(t0):
    i = 0
    q = QC
    for _ in range(2):
        threading.Thread(target=converter, daemon=True).start()
    while not stop.is_set():
        t = time.time() - t0
        raw = f'/dev/shm/sav-{i:06d}.ppm'; p = f'{OUT}/frames/{i:06d}.jpg'
        with LOCK:
            r = q.cmd('screendump', filename=raw)          # PPM: без сжатия — почти не нагружает ВМ
        if 'error' not in r:
            CONVQ.put((raw, p)); frames.append((t, p)); i += 1
        dt = time.time() - t0 - t
        time.sleep(max(0, 0.16 - dt))


# --- сценарий
def mv(x, y, steps=12, dur=0.6):
    global cx, cy
    for k in range(1, steps + 1):
        xx = cx + (x - cx) * k / steps; yy = cy + (y - cy) * k / steps
        vm.qmp([{"execute": "input-send-event", "arguments": {"events": [
            {"type": "abs", "data": {"axis": "x", "value": int(xx * 32767 / 1280)}},
            {"type": "abs", "data": {"axis": "y", "value": int(yy * 32767 / 800)}}]}}])
        time.sleep(dur / steps)
    cx, cy = x, y


def click(x, y, double=False):
    mv(x, y); time.sleep(0.25)
    vm.click(x, y, double=double)


cx, cy = 640, 400
W = lambda s: time.sleep(s)

if __name__ == '__main__':
    if os.path.exists('/srv/saviarde/vm/audio.wav'):
        os.remove('/srv/saviarde/vm/audio.wav')
    t0 = time.time()
    vm.start('/srv/saviarde/out/saviarde-1.0-amd64.iso', 'bios', boot='d')
    time.sleep(1.0)
    QC = Q()
    vm.qmp = qmp_shared          # все команды — через одно соединение
    th = threading.Thread(target=grabber, args=(t0,), daemon=True); th.start()
    log = open(OUT + '/events.txt', 'w')
    ev = lambda m: (log.write(f'{time.time()-t0:7.1f} {m}\n'), log.flush())
    # ждём экран входа
    from PIL import Image
    def bright(box):
        # доля ярких пикселей (текст, значки), в процентах — обои такими не бывают
        with LOCK:
            QC.cmd('screendump', filename='/dev/shm/sav-probe.ppm')
        im = Image.open('/dev/shm/sav-probe.ppm').convert('L').crop(box)
        px = im.tobytes()
        return 100.0 * sum(1 for v in px if v > 140) / len(px)
    W(3); vm.key('ret'); ev('boot')
    # рабочий стол: появился док внизу по центру
    while time.time() - t0 < 700 and bright((420, 725, 860, 770)) < 4:
        W(3)
    W(8)
    ev('desktop')
    # 1. Dock — увеличение значков
    mv(640, 600, dur=0.8); W(0.6)
    for x in range(420, 880, 10):
        mv(x, 748, steps=1, dur=0.05)
    W(0.8); mv(640, 450, dur=0.6); W(1)
    # 2. «Пуск» (клавиша Win) и поиск
    ev('start menu'); vm.key('meta_l'); W(4)
    vm.type_text('kalk') if False else None
    for ch in 'calc': vm.key(ch); W(0.25)
    W(2.5); ev('calculator'); vm.key('ret'); W(9)
    for k in ('7', 'shift-8', '6', 'ret'):
        vm.key(k); W(0.6)
    W(2.5); vm.key('ctrl-q'); W(2)
    # 3. Проводник (Win+E) и «Этот компьютер»
    ev('explorer'); vm.key('meta_l-e'); W(8)
    W(2); vm.key('ctrl-l'); W(0.5); vm.type_text('computer:///'); vm.key('ret'); W(5)
    W(2); vm.key('alt-f4'); W(2)
    # 4. Браузер из дока
    ev('browser'); click(536, 748); W(22)
    vm.key('ctrl-l'); W(0.6); vm.type_text('google.com'); vm.key('ret'); W(10)
    vm.key('ctrl-q'); W(3)
    # 5. Параметры (Win+I)
    ev('settings'); vm.key('meta_l-i'); W(7); W(2); vm.key('alt-f4'); W(2)
    # 6. Блокнот из «Пуска»
    ev('notepad'); vm.key('meta_l'); W(3)
    for ch in 'mous': vm.key(ch); W(0.25)
    W(2); vm.key('ret'); W(7)
    vm.type_text('Privet! Eto SAVIARDE.'); W(2.5)
    vm.key('ctrl-q'); W(1.5); vm.key('tab'); vm.key('tab'); W(1)
    # закрыть без сохранения (кнопка «Не сохранять»), затем финальный кадр
    vm.key('alt-n'); W(2)
    mv(640, 400, dur=0.6); W(4)
    ev('end')
    stop.set(); th.join(2)
    for _ in range(2):
        CONVQ.put(None)
    while not CONVQ.empty():
        time.sleep(0.5)
    time.sleep(2)
    try:
        qmp_shared([{'execute': 'quit'}])
    except Exception:
        pass
    with open(OUT + '/frames.txt', 'w') as f:
        for t, p in frames:
            f.write(f'{t:.3f} {p}\n')
    print('frames', len(frames), 'duration', round(time.time() - t0, 1))
