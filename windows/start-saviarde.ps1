# SAVIARDE — запуск на Windows в VirtualBox (всё хранится в папке скрипта, например E:\SaviardeOS)
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$Here = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Here
$Iso = Join-Path $Here 'saviarde-1.0-amd64.iso'
$VBoxDir = Join-Path $Here 'VirtualBox'
$VmDir = Join-Path $Here 'VMs'
$VmName = 'SAVIARDE'
function Say($t) { Write-Host "`n>>> $t" -ForegroundColor Yellow }

# 1. Склеить образ из частей
if (-not (Test-Path $Iso)) {
    $parts = Get-ChildItem -Path $Here -Filter 'saviarde-1.0-amd64.iso.*.part' | Sort-Object Name
    if ($parts.Count -ne 15) {
        Write-Host "Найдено частей: $($parts.Count) из 15. Скачайте все 15 частей (.00 … .14) в папку $Here и запустите снова." -ForegroundColor Red
        Read-Host 'Нажмите Enter'; exit 1
    }
    Say 'Склеиваю образ из 15 частей...'
    $out = [System.IO.File]::Create($Iso)
    foreach ($p in $parts) { $in = [System.IO.File]::OpenRead($p.FullName); $in.CopyTo($out); $in.Close() }
    $out.Close()
}

# 2. Проверить контрольную сумму
Say 'Проверяю, что образ целый (SHA-256)...'
$expected = ((Get-Content (Join-Path $Here 'saviarde-1.0-amd64.iso.sha256') -Raw).Split(' ')[0]).Trim().ToLower()
$actual = (Get-FileHash $Iso -Algorithm SHA256).Hash.ToLower()
if ($expected -ne $actual) {
    Write-Host 'Образ повреждён. Удалите saviarde-1.0-amd64.iso, перекачайте части и запустите снова.' -ForegroundColor Red
    Read-Host 'Нажмите Enter'; exit 1
}
Write-Host 'Образ в порядке.' -ForegroundColor Green
Get-ChildItem -Path $Here -Filter 'saviarde-1.0-amd64.iso.*.part' | Remove-Item -Force

# 3. VirtualBox на диск E (в папку скрипта)
$VBoxManage = Join-Path $VBoxDir 'VBoxManage.exe'
if (-not (Test-Path $VBoxManage)) {
    $sys = Join-Path $env:ProgramFiles 'Oracle\VirtualBox\VBoxManage.exe'
    if (Test-Path $sys) { $VBoxManage = $sys }
}
if (-not (Test-Path $VBoxManage)) {
    Say 'Скачиваю VirtualBox (бесплатный эмулятор, ~110 МБ)...'
    $base = 'https://download.virtualbox.org/virtualbox'
    try { $ver = (Invoke-WebRequest "$base/LATEST-STABLE.TXT" -UseBasicParsing).Content.Trim() }
    catch { $ver = (Invoke-WebRequest "$base/LATEST.TXT" -UseBasicParsing).Content.Trim() }
    $index = (Invoke-WebRequest "$base/$ver/" -UseBasicParsing).Content
    $exe = [regex]::Match($index, 'VirtualBox-[0-9.]+-[0-9]+-Win\.exe').Value
    $setup = Join-Path $env:TEMP $exe
    Invoke-WebRequest "$base/$ver/$exe" -OutFile $setup -UseBasicParsing

    # VirtualBox 7.x требует Microsoft Visual C++ Redistributable (x64)
    Say 'Ставлю Microsoft Visual C++ Redistributable (нужен для VirtualBox)...'
    $vc = Join-Path $env:TEMP 'vc_redist.x64.exe'
    try {
        Invoke-WebRequest 'https://aka.ms/vs/17/release/vc_redist.x64.exe' -OutFile $vc -UseBasicParsing
        Start-Process -FilePath $vc -ArgumentList '/install /quiet /norestart' -Wait
    } catch { Write-Host 'Не удалось скачать Visual C++ — пробую дальше.' -ForegroundColor DarkYellow }

    Say "Устанавливаю VirtualBox $ver в $VBoxDir ..."
    New-Item -ItemType Directory -Force -Path $VBoxDir | Out-Null
    $log = Join-Path $Here 'virtualbox-install.log'
    # путь БЕЗ обратного слеша в конце: иначе он «съедает» закрывающую кавычку
    $msi = "INSTALLDIR=`"$VBoxDir`""
    $p = Start-Process -FilePath $setup -ArgumentList @('--silent', '--ignore-reboot', '--msiparams', $msi, '--logging', '--msi-log-file', "`"$log`"") -Wait -PassThru
    Write-Host "Код завершения установщика: $($p.ExitCode)"
    $VBoxManage = Join-Path $VBoxDir 'VBoxManage.exe'
    if (-not (Test-Path $VBoxManage)) { $VBoxManage = Join-Path $env:ProgramFiles 'Oracle\VirtualBox\VBoxManage.exe' }
    if (-not (Test-Path $VBoxManage)) {
        # запасной путь: обычный установщик с окнами
        Write-Host ''
        Write-Host 'Тихая установка не получилась. Сейчас откроется обычный установщик VirtualBox.' -ForegroundColor Yellow
        Write-Host "На шаге выбора папки укажите: $VBoxDir  (или оставьте как есть), дальше — «Next/Yes/Install»." -ForegroundColor Yellow
        Start-Process -FilePath $setup -Wait
        $VBoxManage = Join-Path $VBoxDir 'VBoxManage.exe'
        if (-not (Test-Path $VBoxManage)) { $VBoxManage = Join-Path $env:ProgramFiles 'Oracle\VirtualBox\VBoxManage.exe' }
    }
    Remove-Item $setup -Force -ErrorAction SilentlyContinue
    if (-not (Test-Path $VBoxManage)) { Write-Host "Не удалось установить VirtualBox. Пришлите файл $log (если он есть) или скриншот." -ForegroundColor Red; Read-Host 'Нажмите Enter'; exit 1 }
}
function VBM { & $VBoxManage @args; if ($LASTEXITCODE -ne 0) { throw "VBoxManage $args" } }

# 4. Виртуальный компьютер «как ноутбук»: 3 ГБ, 2 ядра, BIOS, 1366x768
$exists = (& $VBoxManage list vms) -match "`"$VmName`""
if (-not $exists) {
    Say 'Создаю виртуальный компьютер SAVIARDE...'
    New-Item -ItemType Directory -Force -Path $VmDir | Out-Null
    VBM createvm --name $VmName --ostype Ubuntu_64 --basefolder $VmDir --register
    VBM modifyvm $VmName --memory 3072 --cpus 2 --vram 128 --graphicscontroller vmsvga --firmware bios `
        --audio-driver default --audio-enabled on --audio-out on --nic1 nat --mouse usbtablet --usb-ohci on `
        --clipboard-mode bidirectional --boot1 dvd --boot2 disk --boot3 none --boot4 none
    $disk = Join-Path $VmDir "$VmName\saviarde-disk.vdi"
    VBM createmedium disk --filename $disk --size 25600 --format VDI
    VBM storagectl $VmName --name SATA --add sata --controller IntelAhci --portcount 2
    VBM storageattach $VmName --storagectl SATA --port 0 --device 0 --type hdd --medium $disk
    VBM storageattach $VmName --storagectl SATA --port 1 --device 0 --type dvddrive --medium $Iso
    VBM setextradata $VmName GUI/LastGuestSizeHint '1366,768'
}

# 5. Запуск
Say 'Запускаю SAVIARDE. Загрузка в эмуляторе занимает 1-3 минуты.'
VBM startvm $VmName --type gui
Write-Host "`nГотово. Окно SAVIARDE открыто. Чтобы запустить снова — просто снова откройте этот файл." -ForegroundColor Green
Start-Sleep 8
