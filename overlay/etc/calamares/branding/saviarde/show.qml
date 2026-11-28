import QtQuick 2.0;
import calamares.slideshow 1.0;

Presentation
{
    id: presentation
    function nextSlide() { presentation.goToNextSlide(); }
    Timer { interval: 7000; running: presentation.activatedInCalamares; repeat: true; onTriggered: nextSlide() }

    Rectangle { anchors.fill: parent; color: "#161616"; z: -1 }

    Slide {
        Image { id: logo1; source: "logo.png"; width: 80; height: 80; anchors.horizontalCenter: parent.horizontalCenter; anchors.top: parent.top; anchors.topMargin: 60 }
        Text { anchors.top: logo1.bottom; anchors.topMargin: 28; width: parent.width; horizontalAlignment: Text.AlignHCenter
               color: "#ECE8E1"; font.pixelSize: 26; font.family: "Geist"; font.weight: Font.DemiBold; text: "Добро пожаловать в SAVIARDE" }
        Text { y: logo1.y + 160; width: parent.width; horizontalAlignment: Text.AlignHCenter; wrapMode: Text.WordWrap
               color: "#A8A39C"; font.pixelSize: 16; font.family: "Geist"; text: "Тёмная, быстрая и своя. Установка займёт 10–20 минут." }
    }
    Slide {
        Text { anchors.centerIn: parent; width: parent.width * 0.8; horizontalAlignment: Text.AlignHCenter; wrapMode: Text.WordWrap
               color: "#ECE8E1"; font.pixelSize: 20; font.family: "Geist"
               text: "<b>Всё уже установлено</b><br/><br/><span style='color:#A8A39C; font-size:15px'>Firefox, LibreOffice, Фотографии, Медиаплеер,<br/>Ножницы, Запись экрана, Калькулятор и Блокнот.</span>" }
    }
    Slide {
        Text { anchors.centerIn: parent; width: parent.width * 0.8; horizontalAlignment: Text.AlignHCenter; wrapMode: Text.WordWrap
               color: "#ECE8E1"; font.pixelSize: 20; font.family: "Geist"
               text: "<b>Центр приложений</b><br/><br/><span style='color:#A8A39C; font-size:15px'>Telegram, Discord, Steam, VLC, OBS и тысячи других программ<br/>устанавливаются в один клик.</span>" }
    }
    Slide {
        Text { anchors.centerIn: parent; width: parent.width * 0.8; horizontalAlignment: Text.AlignHCenter; wrapMode: Text.WordWrap
               color: "#ECE8E1"; font.pixelSize: 20; font.family: "Geist"
               text: "<b>Привычные клавиши</b><br/><br/><span style='color:#A8A39C; font-size:15px'>Win — «Пуск», Win+E — Проводник, Win+Shift+S — снимок области,<br/>Ctrl+Shift+Esc — Диспетчер задач, Win+Пробел — раскладка.</span>" }
    }
    Slide {
        Text { anchors.centerIn: parent; width: parent.width * 0.8; horizontalAlignment: Text.AlignHCenter; wrapMode: Text.WordWrap
               color: "#ECE8E1"; font.pixelSize: 20; font.family: "Geist"
               text: "<b>Восстановление системы</b><br/><br/><span style='color:#A8A39C; font-size:15px'>Timeshift делает снимки системы. Если что-то сломается —верните всё как было за пару минут.</span>" }
    }
}
