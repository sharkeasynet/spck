from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QMessageBox
from PyQt6 import uic 
from PyQt6 import QtWidgets
from PyQt6.QtCore import QUrl 
from PyQt6.QtGui import QDesktopServices
from Menu import UI_MainWindow
import sys 

register_users = {}


class Login(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("./spck/UI/Login.ui", self)
        self.bt_createAccount.clicked.connect(self.ShowRegister)
        self.bt_Login.clicked.connect(self.CheckLogin)

    def ShowRegister(self):
        RegisterPage.show()
        self.close()

    def CheckLogin(self):
        # Lấy dữ liệu từ line edit
        userName = self.le_Lg_email.text()
        password = self.le_Lg_password.text()
        msgBox = QMessageBox()

        # Kiểm tra đăng nhập 
        if not userName or not password:
            msgBox.warning(self, "Lỗi", "Vui lòng điền đầy đủ thông tin")
        elif userName in register_users and register_users[userName] == password:
            msgBox.information(self, "Thông báo", "Đăng nhập thành công")
            MenuPage.show()
            self.close()

        # Sử dụng tài khoản có sẵn 
        if userName == "1" and password == "1":
            msgBox.information(self, "Thông báo", "Đăng nhập thành công")
            MenuPage.show()
            self.close()


class Register(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("./spck/UI/SignUp.ui", self)

        self.bt_SignUp.clicked.connect(self.CheckRegister)
    
    # Tạo phương thức hành động kiểm tra đăng ký (CheckRegister)
    def CheckRegister(self):
        # Gọi biến global để sử dụng 
        global register_users
        # Lấy dữ liệu từ các line edit 
        userName = self.le_email.text()
        password = self.le_password.text()
        RetypePass = self.le_retypePassword.text()
        lenPass = len(password) # Độ dài của mật khẩu
        msgBox = QMessageBox() 

        # Kiểm tra các điều kiện đăng ký
        if not userName or not password or not RetypePass:
            msgBox.warning(self, "Lỗi", "Vui lòng điền đầy đủ thông tin ")
        elif password != RetypePass:
            msgBox.warning(self, "Lỗi", "Mật khẩu không trùng !")
        elif lenPass < 6:
            msgBox.warning(self, "Lỗi", "Mật khẩu ít nhất 6 kí tự !")
        else:
            register_users[userName] = password
            msgBox.information(self, "Thông báo", "Đăng ký thành công")
            LoginPage.show()
            self.close()


class Menu(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("./spck/UI/Menu.ui", self)
        self.pb_logout.clicked.connect(self.Logout)
        self.pushButton.clicked.connect(self.Merry)
        self.pb_video.clicked.connect(self.OpenVideo)
        self.pb_cart.clicked.connect(self.Cart)
        self.label_item1.clicked.connect(self.ShowItem1)
        self.label_item2.clicked.connect(self.ShowItem2)
        self.label_item3.clicked.connect(self.ShowItem3)
        self.pb_buy1.clicked.connect(self.show_dialog)

    def Cart(self):
        CartPage.show()
        self.close()
    def Merry(self):
        msgBox = QMessageBox()
        msgBox.information(self, "Thông báo", "Merry Christmas!")
    def Logout(self):
        LoginPage.show()
        self.close()
    def OpenVideo(self):
        url = QUrl("https://youtu.be/aAkMkVFwAoo?si=28am49l_SN5DzD_2")
        QDesktopServices.openUrl(QUrl(url))

    def ShowItem1(self):
        Item1Page.show()
        self.close()

    def show_dialog(self):
        result = QMessageBox.question(self, 'Close','Are you sure?',
                                      QMessageBox.Ok | QMessageBox.Cancel )
        if result == QMessageBox.Ok:
            print('Yes Clicked')
        else:
            print('no clicked')
    def ShowItem2(self):
        Item2Page.show()
        self.close()

    def ShowItem3(self):
        Item3Page.show()
        self.close()

class Item1(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("./spck/UI/Item1.ui", self)
        self.pb_menu.clicked.connect(self.Menu)
        self.pb_logout.clicked.connect(self.Logout)
        self.pushButton.clicked.connect(self.Merry)
        self.pb_video.clicked.connect(self.OpenVideo)
    def Menu(self):
        MenuPage.show()
        self.close()

    def Logout(self):
        LoginPage.show()
        self.close()

    def OpenVideo(self):
        url = QUrl("https://youtu.be/aAkMkVFwAoo?si=28am49l_SN5DzD_2")
        QDesktopServices.openUrl(QUrl(url))
    def Merry(self):
        msgBox = QMessageBox()
        msgBox.information(self, "Thông báo", "Merry Christmas!")

class Item2(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("./spck/UI/Item2.ui", self)
        self.pb_menu.clicked.connect(self.Menu)
        self.pb_logout.clicked.connect(self.Logout)
        self.pushButton.clicked.connect(self.Merry)
        self.pb_video.clicked.connect(self.OpenVideo)
    def Menu(self):
        MenuPage.show()
        self.close()

    def Logout(self):
        LoginPage.show()
        self.close()

    def OpenVideo(self):
        url = QUrl("https://youtu.be/aAkMkVFwAoo?si=28am49l_SN5DzD_2")
        QDesktopServices.openUrl(QUrl(url))
    def Merry(self):
        msgBox = QMessageBox()
        msgBox.information(self, "Thông báo", "Merry Christmas!")

class Item3(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("./spck/UI/Item3.ui", self)
        self.pb_menu.clicked.connect(self.Menu)
        self.pb_logout.clicked.connect(self.Logout)
        self.pushButton.clicked.connect(self.Merry)
        self.pb_video.clicked.connect(self.OpenVideo)
    def Menu(self):
        MenuPage.show()
        self.close()

    def Logout(self):
        LoginPage.show()
        self.close()

    def OpenVideo(self):
        url = QUrl("https://youtu.be/aAkMkVFwAoo?si=28am49l_SN5DzD_2")
        QDesktopServices.openUrl(QUrl(url))
    def Merry(self):
        msgBox = QMessageBox()
        msgBox.information(self, "Thông báo", "Merry Christmas!")




class Cart(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("./spck/UI/Cart.ui", self)
        self.pb_menu.clicked.connect(self.Menu)
    def Menu(self):
        MenuPage.show()
        self.close()
        self.pb_add.clicked.connect(self.AddItem)
        # Tạo sự kiện nhấn nút pb_delete
        self.pb_delete.clicked.connect(self.DeleteItem)
        self.le_input.returnPressed.connect(self.AddItem)
    
    def Logout(self):
        LoginPage.show()
        self.close()

    def OpenVideo(self):
        url = QUrl("https://youtu.be/aAkMkVFwAoo?si=28am49l_SN5DzD_2")
        QDesktopServices.openUrl(QUrl(url))

    def Merry(self):
        msgBox = QMessageBox()
        msgBox.information(self, "Thông báo", "Merry Christmas!")

    def AddItem(self):
        msgBox = QMessageBox()
        # Lấy dữ liệu từ line edit (le_input)
        name = self.le_input.text()
        # Xác định độ dài của name nhập vào (le_input)
        c_len = len(self.le_input.text())
        
        if c_len >= 1:
            # Thêm giá trị từ line edit (le_input) vào List Widget (list_item)
            self.list_item.addItem(name)
            # Xóa dự liệu từ (le_input)
            self.le_input.clear()
            # Trỏ vào lại (le_input)
            self.le_input.setFocus()
            # Thông báo đã thêm item thành công 
            msgBox.information(self, "Thông báo", f"Đã thêm {name} vào thành công")
        else:
            msgBox.warning(self, "Lỗi", "Cần nhập tên sản phẩm")

    # Hành động xóa item 
    def DeleteItem(self):
        msgBox = QMessageBox()

        # Trỏ vào item mình muốn xóa 
        selected_item = self.list_item.currentItem()
        if selected_item:
            # row(): Xóa phần tử đã chọn và trả lại list mới
            self.list_item.takeItem(self.list_item.row(selected_item))
            msgBox.information(self, "Thông báo", f"Bạn đã xóa thành công")
        else:
            msgBox.warning(self, "Lỗi", "Chưa chọn sản phẩm mình muốn xóa")
    

if __name__ == "__main__":
    app = QApplication(sys.argv)
    LoginPage = Login()
    RegisterPage = Register()
    MenuPage = Menu()
    Item1Page = Item1()
    Item2Page = Item2()
    Item3Page = Item3()
    CartPage = Cart()
    LoginPage.show()
    sys.exit(app.exec())