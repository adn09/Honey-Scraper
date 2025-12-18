from PyQt5.QtWidgets import QMessageBox
import pywinstyles
def MsgBox(title,message):
    messageBox = QMessageBox()
    pywinstyles.apply_style(messageBox,"dark")
    messageBox.setIcon(QMessageBox.Critical)
    messageBox.setWindowTitle(title)
    messageBox.setText(message)
    messageBox.setStyleSheet('QWidget{background-color:rgb(42,42,42);color:whitesmoke;}\nQPushButton{background-color:rgb(50,50,50);color:WhiteSmoke;border:0;padding:5px 10px;margin:0 25%;}\nQPushButton:hover {background-color:rgb(60,60,60);}\nQPushButton:pressed {background-color: rgb(80,80,80);}')
    messageBox.setStandardButtons(QMessageBox.Ok)
    messageBox.exec()