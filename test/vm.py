#!/usr/bin/python3
"""Управление тестовой ВМ QEMU через QMP: запуск, скриншот, нажатия клавиш."""
import json, socket, subprocess, sys, time, os
SOCK='/srv/saviarde/vm/qmp.sock'
def qmp(cmds):
    s=socket.socket(socket.AF_UNIX); s.connect(SOCK); f=s.makefile('rw')
    f.readline(); f.write(json.dumps({"execute":"qmp_capabilities"})+"\n"); f.flush(); f.readline()
    out=[]
    for c in cmds:
        f.write(json.dumps(c)+"\n"); f.flush()
        while True:
            l=json.loads(f.readline())
            if 'return' in l or 'error' in l: out.append(l); break
    s.close(); return out
def hmp(cmd): return qmp([{"execute":"human-monitor-command","arguments":{"command-line":cmd}}])[0]
def start(iso, mode='bios', disk=None, mem=3072, extra=None, boot='d'):
    os.makedirs('/srv/saviarde/vm', exist_ok=True)
    if os.path.exists(SOCK): os.remove(SOCK)
    a=['qemu-system-x86_64','-m',str(mem),'-smp','2','-cpu','max','-machine','q35' if mode=='uefi' else 'pc',
       '-vga','std','-display','none','-qmp',f'unix:{SOCK},server,nowait',
       '-netdev','user,id=n0','-device','e1000,netdev=n0','-usb','-device','usb-tablet',
       '-audiodev','wav,id=snd0,path=/srv/saviarde/vm/audio.wav','-device','intel-hda','-device','hda-duplex,audiodev=snd0',
       '-serial','file:/srv/saviarde/vm/serial.log','-boot',boot]
    if iso: a+=['-cdrom',iso]
    if disk: a+=['-drive',f'file={disk},format=qcow2,if=virtio']
    if mode=='uefi':
        subprocess.run(['cp','/usr/share/OVMF/OVMF_VARS_4M.fd','/srv/saviarde/vm/vars.fd'])
        a+=['-drive','if=pflash,format=raw,readonly=on,file=/usr/share/OVMF/OVMF_CODE_4M.fd',
            '-drive','if=pflash,format=raw,file=/srv/saviarde/vm/vars.fd']
    if extra: a+=extra
    p=subprocess.Popen(a,stdout=open('/srv/saviarde/vm/qemu.log','w'),stderr=subprocess.STDOUT,start_new_session=True)
    open('/srv/saviarde/vm/pid','w').write(str(p.pid)); time.sleep(2); return p.pid
def shot(path):
    tmp='/srv/saviarde/vm/shot.ppm'; hmp(f'screendump {tmp}')
    subprocess.run(['convert',tmp,path],check=True); return path
def key(k): hmp(f'sendkey {k}')
def type_text(t):
    m={';':'semicolon','|':'shift-backslash',',':'comma','>':'shift-dot','<':'shift-comma','"':'shift-apostrophe',"'":'apostrophe','*':'shift-8','(':'shift-9',')':'shift-0','&':'shift-7','~':'shift-grave_accent','$':'shift-4',' ':'spc','\n':'ret','-':'minus','/':'slash','.':'dot',':':'shift-semicolon','_':'shift-minus','=':'equal'}
    for ch in t:
        if ch in m: key(m[ch])
        elif ch.isupper(): key('shift-'+ch.lower())
        else: key(ch)
        time.sleep(0.05)
def stop():
    try: hmp('quit')
    except Exception: pass
if __name__=='__main__':
    c=sys.argv[1]
    if c=='start': print(start(sys.argv[2], *(sys.argv[3:4] or ['bios'])))
    elif c=='shot': print(shot(sys.argv[2]))
    elif c=='key': [ (key(k), time.sleep(0.3)) for k in sys.argv[2:] ]
    elif c=='type': type_text(sys.argv[2])
    elif c=='hmp': print(hmp(' '.join(sys.argv[2:])))
    elif c=='stop': stop()

def click(x, y, double=False, W=1280, H=800, button='left'):
    ev=lambda: [{"type":"abs","data":{"axis":"x","value":int(x*32767/W)}},{"type":"abs","data":{"axis":"y","value":int(y*32767/H)}}]
    qmp([{"execute":"input-send-event","arguments":{"events":ev()}}])
    for _ in range(2 if double else 1):
        qmp([{"execute":"input-send-event","arguments":{"events":[{"type":"btn","data":{"down":True,"button":button}}]}}])
        qmp([{"execute":"input-send-event","arguments":{"events":[{"type":"btn","data":{"down":False,"button":button}}]}}])
        time.sleep(0.08)
if __name__=='__main__' and sys.argv[1] in ('click','dclick','rclick'):
    click(int(sys.argv[2]), int(sys.argv[3]), double=(sys.argv[1]=='dclick'), button='right' if sys.argv[1]=='rclick' else 'left')
if __name__=='__main__' and sys.argv[1]=='ws':   # wait N seconds, then screenshot
    time.sleep(float(sys.argv[2])); shot(sys.argv[3])
