# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QApplication, qApp
import sqlite3
import requests
from datetime import datetime
import math
import traceback


# line notify token
# line_notify_token = 'OxLYsW3ySJ2kwe28LJCRvnH7NO1NSbdySD7GpW8sDWX'
line_notify_token = 'BwxmSDjr6FgFuzmmLbIe4fcxg1cPCmeHWPLRVYmUQrF'
# sqlite
conn = sqlite3.connect('clinic.sqlite')
cursor = conn.cursor()


class Ui_MainWindow(QtWidgets.QMainWindow):

    def __init__(self):
        super(Ui_MainWindow, self).__init__()
        self.setupUi(self)

    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(500, 600)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout = QtWidgets.QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName("gridLayout")
        self.main_label_1 = QtWidgets.QLabel(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.main_label_1.setFont(font)
        self.main_label_1.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.main_label_1.setAlignment(QtCore.Qt.AlignRight|QtCore.Qt.AlignTrailing|QtCore.Qt.AlignVCenter)
        self.main_label_1.setObjectName("main_label_1")
        self.gridLayout.addWidget(self.main_label_1, 2, 0, 1, 1)
        self.main_label_2 = QtWidgets.QLabel(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.main_label_2.setFont(font)
        self.main_label_2.setObjectName("main_label_2")
        self.gridLayout.addWidget(self.main_label_2, 2, 2, 1, 1)

        # 刷新按鈕
        self.refresh_pushButton = QtWidgets.QPushButton(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.refresh_pushButton.setFont(font)
        self.refresh_pushButton.setObjectName("refresh_pushButton")
        self.refresh_pushButton.setText('刷新列表')
        self.gridLayout.addWidget(self.refresh_pushButton, 1, 0, 1, 1)
        self.refresh_pushButton.clicked.connect(self.show_meds)

        # 庫存 label
        self.main_label_stock = QtWidgets.QLabel(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.main_label_stock.setFont(font)
        self.main_label_stock.setAlignment(QtCore.Qt.AlignRight | QtCore.Qt.AlignTrailing | QtCore.Qt.AlignVCenter)
        self.main_label_stock.setObjectName("main_label_stock")
        self.gridLayout.addWidget(self.main_label_stock, 1, 2, 1, 1)

        # 數量 drop down list
        self.main_spinBox = QtWidgets.QSpinBox(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.main_spinBox.setFont(font)
        self.main_spinBox.setObjectName("main_spinBox")
        self.gridLayout.addWidget(self.main_spinBox, 2, 1, 1, 1)

        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")

        # 煎煮按鈕
        self.cook_pushButton = QtWidgets.QPushButton(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.cook_pushButton.setFont(font)
        self.cook_pushButton.setObjectName("cook_pushButton")
        self.horizontalLayout.addWidget(self.cook_pushButton)
        self.cook_pushButton.clicked.connect(self.cook_meds)

        # 售出按鈕
        self.main_pushButton = QtWidgets.QPushButton(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.main_pushButton.setFont(font)
        self.main_pushButton.setObjectName("main_pushButton")
        self.horizontalLayout.addWidget(self.main_pushButton)
        self.main_pushButton.clicked.connect(self.sell_meds)

        self.gridLayout.addLayout(self.horizontalLayout, 3, 0, 1, 3)

        # meds listview
        self.main_listView = QtWidgets.QListView(self.centralwidget)
        self.main_listView.setMinimumSize(QtCore.QSize(0, 300))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.main_listView.setFont(font)
        self.main_listView.setObjectName("main_listView")
        self.gridLayout.addWidget(self.main_listView, 0, 0, 1, 3)
        self.show_meds()
        self.main_listView.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.main_listView.clicked[QtCore.QModelIndex].connect(self.get_meds_list_item)

        # timer
        self.main_label_time = QtWidgets.QLabel(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(12)
        self.main_label_time.setFont(font)
        self.main_label_time.setAlignment(QtCore.Qt.AlignRight|QtCore.Qt.AlignTrailing|QtCore.Qt.AlignVCenter)
        self.main_label_time.setObjectName("main_label_time")
        self.timer = QtCore.QTimer()
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self.show_time)
        self.timer.start()
        self.gridLayout.addWidget(self.main_label_time, 6, 1, 2, 2)

        # toolbar
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.toolBar = QtWidgets.QToolBar(MainWindow)
        self.toolBar.setToolButtonStyle(QtCore.Qt.ToolButtonTextUnderIcon)
        self.toolBar.setObjectName("toolBar")
        MainWindow.addToolBar(QtCore.Qt.TopToolBarArea, self.toolBar)

        # action 藥材管理
        self.actionHerbManagement = QtWidgets.QAction(MainWindow)
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("./Resource/herbs.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.actionHerbManagement.setIcon(icon)
        font = QtGui.QFont()
        font.setPointSize(12)
        self.actionHerbManagement.setFont(font)
        self.actionHerbManagement.setIconVisibleInMenu(True)
        self.actionHerbManagement.setObjectName("actionHerbManagement")
        self.actionHerbManagement.triggered.connect(self.show_ui_herbs)

        # action 湯藥管理
        self.actionMedsManagement = QtWidgets.QAction(MainWindow)
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap("./Resource/remedy.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.actionMedsManagement.setIcon(icon1)
        font = QtGui.QFont()
        font.setPointSize(12)
        self.actionMedsManagement.setFont(font)
        self.actionMedsManagement.setObjectName("actionMedsManagement")
        self.actionMedsManagement.triggered.connect(self.show_ui_meds)

        # action 歷史紀錄
        self.actionHistory = QtWidgets.QAction(MainWindow)
        icon2 = QtGui.QIcon()
        icon2.addPixmap(QtGui.QPixmap("./Resource/scroll.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.actionHistory.setIcon(icon2)
        font = QtGui.QFont()
        font.setPointSize(12)
        self.actionHistory.setFont(font)
        self.actionHistory.setObjectName("actionHistory")
        self.actionHistory.triggered.connect(self.show_ui_history)

        self.actionExit = QtWidgets.QAction(MainWindow)
        icon3 = QtGui.QIcon()
        icon3.addPixmap(QtGui.QPixmap("./Resource/exit.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.actionExit.setIcon(icon3)
        font = QtGui.QFont()
        font.setPointSize(12)
        self.actionExit.setFont(font)
        self.actionExit.setObjectName("actionExit")
        self.actionExit.triggered.connect(qApp.quit)
        self.toolBar.addAction(self.actionHerbManagement)
        self.toolBar.addAction(self.actionMedsManagement)
        self.toolBar.addAction(self.actionHistory)
        self.toolBar.addSeparator()
        self.toolBar.addAction(self.actionExit)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "藥材庫存管理系統"))
        self.main_label_1.setText(_translate("MainWindow", "數量"))
        self.cook_pushButton.setText(_translate("MainWindow", "煎煮"))
        self.main_pushButton.setText(_translate("MainWindow", "售出"))
        self.main_label_2.setText(_translate("MainWindow", "包"))
        raw_datetime = QtCore.QDateTime.currentDateTime()
        datetime = raw_datetime.toString('yyyy-MM-dd (ddd) hh:mm:ss')
        self.main_label_time.setText(_translate("MainWindow", "系統時間：" + datetime))
        self.main_label_stock.setText(_translate("MainWindow", "庫存：0 包"))
        self.toolBar.setWindowTitle(_translate("MainWindow", "toolBar"))
        self.actionHerbManagement.setText(_translate("MainWindow", "藥材管理"))
        self.actionMedsManagement.setText(_translate("MainWindow", "湯藥管理"))
        self.actionHistory.setText(_translate("MainWindow", "歷史紀錄"))
        self.actionExit.setText(_translate("MainWindow", "關閉程式"))

    # 呼叫藥材管理視窗
    def show_ui_herbs(self):
        self.ui_herbs = Ui_Herbs()
        self.ui_herbs.show()

    # 呼叫湯藥管理視窗
    def show_ui_meds(self):
        self.ui_meds = Ui_Meds()
        self.ui_meds.show()

    # # 呼叫歷史紀錄視窗
    def show_ui_history(self):
        self.ui_history = Ui_History()
        self.ui_history.show()

    # 顯示首頁湯藥listview
    def show_meds(self):
        meds_list = []
        cursor.execute('SELECT id, name FROM meds')
        conn.commit()
        for row in cursor.fetchall():
            meds_list.append(row[1])
        self.meds_list_model = QtGui.QStandardItemModel()
        for m in meds_list:
            self.meds_list_model.appendRow(QtGui.QStandardItem(m))
        self.main_listView.setModel(self.meds_list_model)

    # 顯示湯藥庫存
    def get_meds_list_item(self, index):
        try:
            item = self.meds_list_model.itemFromIndex(index)
            cursor.execute('SELECT stock_pack FROM meds WHERE name = ?', (item.text(),))
            conn.commit()
            result = cursor.fetchone()
            self.main_label_stock.setText("庫存：" + str(result[0]) + " 包")
        except TypeError:
            self.show_meds()

    # 煎煮按鈕
    def cook_meds(self):
        try:
            meds_name = self.main_listView.selectedIndexes()[0].data()
            stock_pack = int(self.main_label_stock.text().lstrip('庫存：').rstrip(' 包'))
            cook_pack = int(self.main_spinBox.text())
            if cook_pack == 0:
                return
            cursor.execute('SELECT mi.herbs_id, h.name, h.stock_g, mi.amount_g \
                        FROM meds AS m, meds_ingredient AS mi, herbs AS h \
                        WHERE mi.meds_id = m.id AND mi.herbs_id = h.id AND m.name = ?', (meds_name,))
            conn.commit()
            result = cursor.fetchall()
            stock_check = False
            stock_check_text = ''
            # 檢查庫存是否足夠
            for row in result:
                herb_name = row[1]
                herb_stock = row[2]
                herb_use_amount = row[3]
                herb_use_amount = herb_use_amount * float(cook_pack)
                if herb_stock < herb_use_amount:
                    stock_check = True
                    stock_check_text += (herb_name + ' 庫存不足' + str(herb_use_amount - herb_stock) + 'g\n')
            if stock_check is True:
                error_message = QtWidgets.QMessageBox()
                error_message.setIcon(QtWidgets.QMessageBox.Critical)
                error_message.setText(stock_check_text)
                error_message.setWindowTitle("藥材庫存不足")
                error_message.exec()
                return
            else:
                cook_check_message = QtWidgets.QMessageBox()
                cook_check_message.setIcon(QtWidgets.QMessageBox.Question)
                cook_check_message.setWindowTitle('煎煮湯藥')
                cook_check_message.setText(meds_name + ' 煎煮 ' + str(cook_pack) + '包？')
                cook_check_message.setStandardButtons(QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.Cancel)
                cook_check_message.setDefaultButton(QtWidgets.QMessageBox.Cancel)
                cook_check_message.button(QtWidgets.QMessageBox.Yes).setText('確定')
                cook_check_message.button(QtWidgets.QMessageBox.Cancel).setText('取消')
                reply = cook_check_message.exec()
                if reply == QtWidgets.QMessageBox.Yes:
                    new_stock_pack = stock_pack + cook_pack
                    for row in result:
                        herb_name = row[1]
                        herb_stock = row[2]
                        herb_use_amount = row[3]
                        herb_use_amount = herb_use_amount * float(cook_pack)
                        herb_edited_stock = herb_stock - herb_use_amount
                        cursor.execute('UPDATE herbs SET stock_g = ? WHERE name = ?', (herb_edited_stock, herb_name))
                        conn.commit()
                    cursor.execute('UPDATE meds SET stock_pack = ? WHERE name = ?', (new_stock_pack, meds_name))
                    conn.commit()
                    self.main_label_stock.setText('庫存：' + str(new_stock_pack) + ' 包')
                    # Select 湯藥id
                    cursor.execute('SELECT id FROM meds WHERE name = ?', (meds_name,))
                    conn.commit()
                    med_id = cursor.fetchone()[0]
                    # 輸入歷史紀錄
                    current_datetime = datetime.now()
                    cursor.execute('INSERT OR IGNORE INTO history '
                                   '(action_name, meds_id, meds_name, number_pack, datetime)'
                                   'VALUES (?, ?, ?, ?, ?)', ('煎煮', med_id, meds_name, cook_pack, current_datetime))
                    conn.commit()
        except IndexError:
            return

    # 售出按鈕
    def sell_meds(self):
        try:
            item = self.main_listView.selectedIndexes()[0].data()
            stock_pack = int(self.main_label_stock.text().lstrip('庫存：').rstrip(' 包'))
            sell_pack = int(self.main_spinBox.text())
            if stock_pack == 0:
                error_message = QtWidgets.QMessageBox()
                error_message.setIcon(QtWidgets.QMessageBox.Critical)
                error_message.setText("已無庫存！")
                error_message.setWindowTitle("錯誤")
                error_message.exec()
                return
            elif stock_pack < sell_pack:
                error_message = QtWidgets.QMessageBox()
                error_message.setIcon(QtWidgets.QMessageBox.Critical)
                error_message.setText("庫存不夠！")
                error_message.setWindowTitle("錯誤")
                error_message.exec()
                return
            elif sell_pack == 0:
                return
            else:
                sell_check_message = QtWidgets.QMessageBox()
                sell_check_message.setIcon(QtWidgets.QMessageBox.Question)
                sell_check_message.setWindowTitle('售出湯藥')
                sell_check_message.setText(item + ' 售出 ' + str(sell_pack) + '包？')
                sell_check_message.setStandardButtons(QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.Cancel)
                sell_check_message.setDefaultButton(QtWidgets.QMessageBox.Cancel)
                sell_check_message.button(QtWidgets.QMessageBox.Yes).setText('確定')
                sell_check_message.button(QtWidgets.QMessageBox.Cancel).setText('取消')
                reply = sell_check_message.exec()
                if reply == QtWidgets.QMessageBox.Yes:
                    new_stock_pack = stock_pack - sell_pack
                    # 更新庫存數量
                    cursor.execute('UPDATE meds SET stock_pack = ? WHERE name = ?', (new_stock_pack, item))
                    conn.commit()
                    self.main_label_stock.setText('庫存：' + str(new_stock_pack) + ' 包')
                    # Select 湯藥id
                    cursor.execute('SELECT id FROM meds WHERE name = ?', (item, ))
                    conn.commit()
                    med_id = cursor.fetchone()[0]
                    # 輸入歷史紀錄
                    current_datetime = datetime.now()
                    cursor.execute('INSERT OR IGNORE INTO history '
                                   '(action_name, meds_id, meds_name, number_pack, datetime) '
                                   'VALUES (?, ?, ?, ?, ?)', ('售出', med_id, item, sell_pack, current_datetime))
                    conn.commit()
        except IndexError:
            return

    # 顯示系統時間
    def show_time(self):
        dt = QtCore.QDateTime.currentDateTime()
        self.main_label_time.setText("系統時間：" + dt.toString('yyyy-MM-dd (ddd) hh:mm:ss'))


class Ui_Herbs(QtWidgets.QMainWindow):

    def __init__(self):
        super(Ui_Herbs, self).__init__()
        self.setupUi(self)

    def setupUi(self, MainWindow):
        MainWindow.setObjectName("Ui_Herbs")
        MainWindow.resize(800, 600)
        MainWindow.setWindowTitle("藥材管理")
        self.centralwidget = QtWidgets.QWidget(self)
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout = QtWidgets.QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName("gridLayout")
        self.verticalLayout_4 = QtWidgets.QVBoxLayout()
        self.verticalLayout_4.setSpacing(10)
        self.verticalLayout_4.setObjectName("verticalLayout_4")

        # 新增藥材按鈕
        self.herbs_b_insert = QtWidgets.QPushButton(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_b_insert.setFont(font)
        self.herbs_b_insert.setObjectName("herbs_b_insert")
        self.verticalLayout_4.addWidget(self.herbs_b_insert)
        self.herbs_b_insert.setText("新增藥材")
        self.herbs_b_insert.clicked.connect(self.show_ui_herbs_insert)

        # 編輯藥材按鈕
        self.herbs_b_edit = QtWidgets.QPushButton(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_b_edit.setFont(font)
        self.herbs_b_edit.setObjectName("herbs_b_edit")
        self.verticalLayout_4.addWidget(self.herbs_b_edit)
        self.herbs_b_edit.setText("編輯藥材")
        self.herbs_b_edit.clicked.connect(self.show_ui_herbs_edit)

        # 刪除藥材按鈕
        self.herbs_b_delete = QtWidgets.QPushButton(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_b_delete.setFont(font)
        self.herbs_b_delete.setObjectName("herbs_b_delete")
        self.herbs_b_delete.setText("刪除藥材")
        self.verticalLayout_4.addWidget(self.herbs_b_delete)
        self.herbs_b_delete.clicked.connect(self.delete_herbs_check)

        # 進貨按鈕
        self.herbs_b_purchase = QtWidgets.QPushButton(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_b_purchase.setFont(font)
        self.herbs_b_purchase.setObjectName("herbs_b_purchase")
        self.herbs_b_purchase.setText("進貨")
        self.verticalLayout_4.addWidget(self.herbs_b_purchase)
        self.herbs_b_purchase.clicked.connect(self.herb_purchase)

        # 關閉按鈕
        self.herbs_b_exit = QtWidgets.QPushButton(self.centralwidget)
        self.herbs_b_exit.setMinimumSize(QtCore.QSize(180, 0))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_b_exit.setFont(font)
        self.herbs_b_exit.setObjectName("herbs_b_exit")
        self.herbs_b_exit.setText("關閉")
        self.herbs_b_exit.clicked.connect(self.close)
        self.verticalLayout_4.addWidget(self.herbs_b_exit)

        self.gridLayout.addLayout(self.verticalLayout_4, 0, 2, 1, 1)
        self.verticalLayout_3 = QtWidgets.QVBoxLayout()
        self.verticalLayout_3.setObjectName("verticalLayout_3")

        # 藥材表格
        self.herbs_tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.herbs_tableWidget.setMinimumSize(QtCore.QSize(0, 300))
        self.herbs_tableWidget.setObjectName("herbs_tableWidget")
        self.herbs_tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.herbs_tableWidget.setColumnCount(4)
        self.herbs_tableWidget.setRowCount(0)
        self.herbs_tableWidget.setHorizontalHeaderLabels(['藥材名稱', '庫存 (g)', '成本/斤', '最小單位 (斤)'])
        # 從資料庫書輸入藥材資料
        cursor.execute('SELECT name, stock_g, cost_per_catty, minimum_unit FROM herbs')
        conn.commit()
        result = cursor.fetchall()
        for row_number, row_data in enumerate(result):
            self.herbs_tableWidget.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                item = QtWidgets.QTableWidgetItem(str(data))
                if column_number != 1:
                    item.setFlags(QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsEnabled)
                self.herbs_tableWidget.setItem(row_number, column_number, item)
        self.herbs_tableWidget.cellChanged.connect(self.edit_tableWidget_stock)
        self.herbs_tableWidget.itemSelectionChanged.connect(self.row_selected_changed)
        self.herbs_tableWidget.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.verticalLayout_3.addWidget(self.herbs_tableWidget)

        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")

        self.herbs_scrollArea = QtWidgets.QScrollArea(self.centralwidget)
        self.herbs_scrollArea.setObjectName("herbs_scrollArea")
        self.herbs_scrollArea.setWidgetResizable(True)
        self.herbs_scrollArea_WidgetContents = QtWidgets.QWidget(self.herbs_scrollArea)
        self.herbs_scrollArea_WidgetContents.setGeometry(QtCore.QRect(0, 0, 585, 243))
        self.herbs_scrollArea_Layout = QtWidgets.QGridLayout(self.herbs_scrollArea_WidgetContents)
        self.herbs_label_detail = QtWidgets.QLabel()
        self.herbs_label_detail.setGeometry(QtCore.QRect(0, 0, 585, 243))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_label_detail.setFont(font)
        self.herbs_label_detail.setAlignment(QtCore.Qt.AlignLeading | QtCore.Qt.AlignLeft | QtCore.Qt.AlignTop)
        self.herbs_label_detail.setMargin(5)
        self.herbs_label_detail.setObjectName("herbs_label_detail")
        self.herbs_scrollArea_Layout.addWidget(self.herbs_label_detail)
        self.herbs_scrollArea.setWidget(self.herbs_scrollArea_WidgetContents)
        self.horizontalLayout.addWidget(self.herbs_scrollArea)

        self.herbs_scrollArea2 = QtWidgets.QScrollArea(self.centralwidget)
        self.herbs_scrollArea2.setObjectName("herbs_scrollArea")
        self.herbs_scrollArea2.setWidgetResizable(True)
        self.herbs_scrollArea_WidgetContents2 = QtWidgets.QWidget(self.herbs_scrollArea2)
        self.herbs_scrollArea_WidgetContents2.setGeometry(QtCore.QRect(0, 0, 585, 243))
        self.herbs_scrollArea_Layout2 = QtWidgets.QGridLayout(self.herbs_scrollArea_WidgetContents2)
        self.herbs_label_detail2 = QtWidgets.QLabel()
        self.herbs_label_detail2.setGeometry(QtCore.QRect(0, 0, 585, 243))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_label_detail2.setFont(font)
        self.herbs_label_detail2.setAlignment(QtCore.Qt.AlignLeading | QtCore.Qt.AlignLeft | QtCore.Qt.AlignTop)
        self.herbs_label_detail2.setMargin(5)
        self.herbs_label_detail2.setObjectName("herbs_label_detail2")
        self.herbs_scrollArea_Layout2.addWidget(self.herbs_label_detail2)
        self.herbs_scrollArea2.setWidget(self.herbs_scrollArea_WidgetContents2)
        self.horizontalLayout.addWidget(self.herbs_scrollArea2)
        self.verticalLayout_3.addLayout(self.horizontalLayout)

        self.gridLayout.addLayout(self.verticalLayout_3, 0, 1, 1, 1)
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QtWidgets.QStatusBar(self)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

    # 新增藥材按鈕 - 呼叫新增藥材視窗
    def show_ui_herbs_insert(self):
        self.ui_herbs_insertDialog = Ui_Herbs_InsertDialog()
        if self.ui_herbs_insertDialog.exec() == QtWidgets.QDialog.Accepted:
            self.setupUi(self)
            self.herbs_tableWidget.scrollToBottom()

    # 編輯藥材按鈕 - 呼叫編輯藥材視窗
    def show_ui_herbs_edit(self):
        try:
            selected_row_text = self.herbs_tableWidget.selectedItems()[0].text()
            self.ui_herbs_editDialog = Ui_Herbs_EditDialog(selected_row_text)
            if self.ui_herbs_editDialog.exec() == QtWidgets.QDialog.Accepted:
                self.setupUi(self)
        except Exception as e:
            print(e.__class__.__name__)

    # 刪除藥材按鈕
    def delete_herbs_check(self):
        try:
            selected_row_text = self.herbs_tableWidget.selectedItems()[0].text()
            check_text = '刪除 ' + selected_row_text + '？'
            delete_check_message = QtWidgets.QMessageBox()
            delete_check_message.setIcon(QtWidgets.QMessageBox.Question)
            delete_check_message.setWindowTitle('刪除藥材')
            delete_check_message.setText(check_text)
            delete_check_message.setStandardButtons(QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.Cancel)
            delete_check_message.setDefaultButton(QtWidgets.QMessageBox.Cancel)
            delete_check_message.button(QtWidgets.QMessageBox.Yes).setText('確定')
            delete_check_message.button(QtWidgets.QMessageBox.Cancel).setText('取消')
            reply = delete_check_message.exec()
            if reply == QtWidgets.QMessageBox.Yes:
                cursor.execute('SELECT id FROM herbs WHERE name = ?', (selected_row_text,))
                conn.commit()
                herbs_id = cursor.fetchone()[0]
                cursor.execute('DELETE FROM meds_ingredient WHERE herbs_id = ?', (herbs_id,))
                conn.commit()
                cursor.execute('DELETE FROM herbs WHERE name = ?', (selected_row_text, ))
                conn.commit()
                self.setupUi(self)
        except IndexError:
            pass

    # 進貨按鈕
    def herb_purchase(self):
        try:
            self.ui_herbs_purchaseDialog = Ui_Herbs_PurchaseDialog()
            self.ui_herbs_purchaseDialog.exec()
        except Exception:
            print(traceback.format_exc())

    # 選取藥材 - 顯示藥材詳細資料
    def row_selected_changed(self):
        selected_row_name_text = self.herbs_tableWidget.selectedItems()[0].text()
        selected_row_stock_text = self.herbs_tableWidget.selectedItems()[1].text()
        selected_row_cost_catty_text = self.herbs_tableWidget.selectedItems()[2].text()
        selected_row_cost_money_text = self.herbs_tableWidget.selectedItems()[3].text()
        cursor.execute('SELECT m.name, mi.amount_g \
            FROM meds AS m, meds_ingredient AS mi, herbs AS h \
            WHERE mi.meds_id = m.id AND mi.herbs_id = h.id AND h.name = ?', (selected_row_name_text,))
        conn.commit()
        result = cursor.fetchall()
        ingredient_text = '用於湯藥：\n'
        if len(result) != 0:
            for num, row in enumerate(result):
                ingredient_text += (str(num + 1) + '. ' + row[0] + '：' + str(row[1]) + 'g\n')
        else:
            ingredient_text += '無'
        # self.herbs_label_detail.setText('藥材名稱：' + selected_row_name_text + '\n' +
        #                                 '庫存：' + selected_row_stock_text + 'g\n' +
        #                                 '成本：' + selected_row_cost_catty_text + '元/斤 (' +
        #                                 selected_row_cost_money_text + '元/錢)\n')
        self.herbs_label_detail.setText('藥材名稱：' + selected_row_name_text + '\n' +
                                        '庫存：' + selected_row_stock_text + 'g\n' +
                                        '成本：' + selected_row_cost_catty_text + '元/斤\n')
        self.herbs_label_detail2.setText(ingredient_text)

    # 編輯藥材表格
    def edit_tableWidget_stock(self, row, col):
        stock_text = self.herbs_tableWidget.item(row, col).text()
        herb_name = self.herbs_tableWidget.item(row, 0).text()
        try:
            stock_float = float(stock_text)
            cursor.execute('UPDATE herbs SET stock_g = ? WHERE name = ?', (stock_float, herb_name))
            conn.commit()
        except ValueError:
            error_message = QtWidgets.QMessageBox()
            error_message.setIcon(QtWidgets.QMessageBox.Critical)
            error_message.setText("請輸入數字！")
            error_message.setWindowTitle("錯誤")
            error_message.exec()


class Ui_Herbs_InsertDialog(QtWidgets.QDialog):

    def __init__(self):
        super(Ui_Herbs_InsertDialog, self).__init__()
        self.setWindowTitle("新增藥材")
        self.setObjectName("Ui_Herbs_InsertDialog")
        self.resize(400, 300)
        self.formLayout = QtWidgets.QFormLayout(self)
        self.formLayout.setObjectName("formLayout")
        self.label = QtWidgets.QLabel(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label.setText("藥材名稱 (必填)")
        self.formLayout.setWidget(0, QtWidgets.QFormLayout.LabelRole, self.label)
        self.label_2 = QtWidgets.QLabel(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label_2.setFont(font)
        self.label_2.setObjectName("label_2")
        self.label_2.setText("庫存 (公克)")
        self.formLayout.setWidget(2, QtWidgets.QFormLayout.LabelRole, self.label_2)
        self.label_3 = QtWidgets.QLabel(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label_3.setFont(font)
        self.label_3.setObjectName("label_3")
        self.label_3.setText("進貨價錢 (一斤)")
        self.formLayout.setWidget(4, QtWidgets.QFormLayout.LabelRole, self.label_3)
        self.herbs_insert_lineEdit_cost = QtWidgets.QLineEdit(self)
        self.herbs_insert_lineEdit_cost.setMinimumSize(QtCore.QSize(0, 40))
        self.herbs_insert_lineEdit_cost.setMaximumSize(QtCore.QSize(16777215, 16777215))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_insert_lineEdit_cost.setFont(font)
        self.herbs_insert_lineEdit_cost.setObjectName("herbs_insert_lineEdit_cost")
        self.formLayout.setWidget(5, QtWidgets.QFormLayout.SpanningRole, self.herbs_insert_lineEdit_cost)
        self.herbs_insert_buttonBox = QtWidgets.QDialogButtonBox(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_insert_buttonBox.setFont(font)
        self.herbs_insert_buttonBox.setOrientation(QtCore.Qt.Horizontal)
        self.herbs_insert_buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.Cancel|QtWidgets.QDialogButtonBox.Ok)
        self.herbs_insert_buttonBox.setCenterButtons(False)
        self.herbs_insert_buttonBox.setObjectName("herbs_insert_buttonBox")
        self.herbs_insert_buttonBox.button(QtWidgets.QDialogButtonBox.Ok).setText('確定')
        self.herbs_insert_buttonBox.button(QtWidgets.QDialogButtonBox.Cancel).setText('取消')
        self.formLayout.setWidget(8, QtWidgets.QFormLayout.SpanningRole, self.herbs_insert_buttonBox)
        self.herbs_insert_lineEdit_name = QtWidgets.QLineEdit(self)
        self.herbs_insert_lineEdit_name.setMinimumSize(QtCore.QSize(0, 40))
        self.herbs_insert_lineEdit_name.setMaximumSize(QtCore.QSize(16777215, 16777215))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_insert_lineEdit_name.setFont(font)
        self.herbs_insert_lineEdit_name.setObjectName("herbs_insert_lineEdit_name")
        self.formLayout.setWidget(1, QtWidgets.QFormLayout.SpanningRole, self.herbs_insert_lineEdit_name)
        self.herbs_insert_lineEdit_stock = QtWidgets.QLineEdit(self)
        self.herbs_insert_lineEdit_stock.setMinimumSize(QtCore.QSize(0, 40))
        self.herbs_insert_lineEdit_stock.setMaximumSize(QtCore.QSize(16777215, 16777215))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_insert_lineEdit_stock.setFont(font)
        self.herbs_insert_lineEdit_stock.setObjectName("herbs_insert_lineEdit_stock")
        self.formLayout.setWidget(3, QtWidgets.QFormLayout.SpanningRole, self.herbs_insert_lineEdit_stock)
        self.herbs_insert_lineEdit_name.setFocus()

        # 最小單位
        self.label_4 = QtWidgets.QLabel(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label_4.setFont(font)
        self.label_4.setObjectName("label_4")
        self.label_4.setText("最小單位 (斤) (必填)")
        self.formLayout.setWidget(6, QtWidgets.QFormLayout.LabelRole, self.label_4)
        self.herbs_insert_lineEdit_minimum_unit = QtWidgets.QLineEdit(self)
        self.herbs_insert_lineEdit_minimum_unit.setMinimumSize(QtCore.QSize(0, 40))
        self.herbs_insert_lineEdit_minimum_unit.setMaximumSize(QtCore.QSize(16777215, 16777215))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_insert_lineEdit_minimum_unit.setFont(font)
        self.herbs_insert_lineEdit_minimum_unit.setObjectName("herbs_insert_lineEdit_minimum_unit")
        self.herbs_insert_lineEdit_minimum_unit.setText('1')
        self.formLayout.setWidget(7, QtWidgets.QFormLayout.SpanningRole, self.herbs_insert_lineEdit_minimum_unit)

        self.herbs_insert_buttonBox.accepted.connect(self.accept)
        self.herbs_insert_buttonBox.rejected.connect(self.reject)
        QtCore.QMetaObject.connectSlotsByName(self)

    def accept(self):
        herb_name = self.herbs_insert_lineEdit_name.text()
        herb_stock_g = self.herbs_insert_lineEdit_stock.text()
        herb_cost_catty = self.herbs_insert_lineEdit_cost.text()
        herb_minimum_unit = self.herbs_insert_lineEdit_minimum_unit.text()
        error_message = QtWidgets.QMessageBox()
        error_message.setIcon(QtWidgets.QMessageBox.Critical)
        error_message.setText("請輸入藥材名稱！")
        error_message.setWindowTitle("錯誤")
        herb_stock_g_check = False
        herb_cost_catty_check = False
        if herb_name is '':
            error_message.exec()
        else:
            cursor.execute('SELECT * FROM herbs WHERE name = ?', (herb_name, ))
            conn.commit()
            if len(cursor.fetchall()) != 0:
                error_message.setText("藥材重複！")
                error_message.exec()
                return
            else:
                if herb_stock_g is not '':
                    try:
                        herb_stock_g = float(herb_stock_g)
                        herb_minimum_unit = int(herb_minimum_unit)
                        herb_stock_g_check = True
                    except ValueError:
                        error_message.setText("請輸入數字！")
                        error_message.exec()
                        return
                if herb_cost_catty is not '':
                    try:
                        herb_cost_catty = int(herb_cost_catty)
                        herb_cost_money = float(herb_cost_catty) / 160
                        herb_cost_catty_check = True
                    except ValueError:
                        error_message.setText("請輸入數字！")
                        error_message.exec()
                        return
                if herb_stock_g_check is True:
                    if herb_cost_catty_check is True:
                        insert_query = 'INSERT OR IGNORE INTO herbs (name, stock_g, cost_per_catty, cost_per_money' \
                                       ', minimum_unit) VALUES (?, ?, ?, ?, ?)'
                        cursor.execute(insert_query, (herb_name, herb_stock_g, herb_cost_catty, herb_cost_money
                                                      , herb_minimum_unit))
                    else:
                        insert_query = 'INSERT OR IGNORE INTO herbs (name, stock_g, minimum_unit)' \
                                       'VALUES (?, ?, ?)'
                        cursor.execute(insert_query, (herb_name, herb_stock_g, herb_minimum_unit))
                else:
                    if herb_cost_catty_check is True:
                        insert_query = 'INSERT OR IGNORE INTO herbs (name, cost_per_catty, cost_per_money' \
                                       ', minimum_unit) VALUES (?, ?, ?, ?)'
                        cursor.execute(insert_query, (herb_name, herb_cost_catty, herb_cost_money, herb_minimum_unit))
                    else:
                        insert_query = 'INSERT OR IGNORE INTO herbs (name, minimum_unit)' \
                                       'VALUES (?, ?)'
                        cursor.execute(insert_query, (herb_name, herb_minimum_unit))
                conn.commit()
                self.close()
                super(Ui_Herbs_InsertDialog, self).accept()


class Ui_Herbs_EditDialog(QtWidgets.QDialog):

    def __init__(self, original_name):

        super(Ui_Herbs_EditDialog, self).__init__()

        cursor.execute('SELECT * FROM herbs WHERE name = ?', (original_name, ))
        conn.commit()
        result = cursor.fetchone()
        self.original_name = result[1]
        self.original_stock_g = result[2]
        self.original_cost_per_catty = result[3]
        self.original_minimum_unit = result[5]

        self.setWindowTitle("編輯藥材")
        self.setObjectName("Ui_Herbs_EditDialog")
        self.resize(400, 300)
        self.formLayout = QtWidgets.QFormLayout(self)
        self.formLayout.setObjectName("formLayout")
        self.label = QtWidgets.QLabel(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label.setText("藥材名稱 (必填)")
        self.formLayout.setWidget(0, QtWidgets.QFormLayout.LabelRole, self.label)
        self.label_2 = QtWidgets.QLabel(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label_2.setFont(font)
        self.label_2.setObjectName("label_2")
        self.label_2.setText("庫存 (公克)")
        self.formLayout.setWidget(2, QtWidgets.QFormLayout.LabelRole, self.label_2)
        self.label_3 = QtWidgets.QLabel(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label_3.setFont(font)
        self.label_3.setObjectName("label_3")
        self.label_3.setText("進貨價錢 (一斤)")
        self.formLayout.setWidget(4, QtWidgets.QFormLayout.LabelRole, self.label_3)
        self.herbs_edit_buttonBox = QtWidgets.QDialogButtonBox(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_edit_buttonBox.setFont(font)
        self.herbs_edit_buttonBox.setOrientation(QtCore.Qt.Horizontal)
        self.herbs_edit_buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.Cancel|QtWidgets.QDialogButtonBox.Ok)
        self.herbs_edit_buttonBox.setObjectName("herbs_edit_buttonBox")
        self.formLayout.setWidget(8, QtWidgets.QFormLayout.SpanningRole, self.herbs_edit_buttonBox)
        self.herbs_edit_lineEdit_name = QtWidgets.QLineEdit(self)
        self.herbs_edit_lineEdit_name.setMinimumSize(QtCore.QSize(0, 40))
        self.herbs_edit_lineEdit_name.setMaximumSize(QtCore.QSize(16777215, 16777215))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_edit_lineEdit_name.setFont(font)
        self.herbs_edit_lineEdit_name.setObjectName("herbs_edit_lineEdit_name")
        self.herbs_edit_lineEdit_name.setText(str(original_name))
        self.formLayout.setWidget(1, QtWidgets.QFormLayout.SpanningRole, self.herbs_edit_lineEdit_name)
        self.herbs_edit_lineEdit_cost = QtWidgets.QLineEdit(self)
        self.herbs_edit_lineEdit_cost.setMinimumSize(QtCore.QSize(0, 40))
        self.herbs_edit_lineEdit_cost.setMaximumSize(QtCore.QSize(16777215, 16777215))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_edit_lineEdit_cost.setFont(font)
        self.herbs_edit_lineEdit_cost.setObjectName("herbs_edit_lineEdit_cost")
        if self.original_cost_per_catty is not None:
            self.herbs_edit_lineEdit_cost.setText(str(self.original_cost_per_catty))
        self.formLayout.setWidget(5, QtWidgets.QFormLayout.SpanningRole, self.herbs_edit_lineEdit_cost)
        self.herbs_edit_lineEdit_stock = QtWidgets.QLineEdit(self)
        self.herbs_edit_lineEdit_stock.setMinimumSize(QtCore.QSize(0, 40))
        self.herbs_edit_lineEdit_stock.setMaximumSize(QtCore.QSize(16777215, 16777215))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_edit_lineEdit_stock.setFont(font)
        self.herbs_edit_lineEdit_stock.setObjectName("herbs_edit_lineEdit_stock")
        if self.original_stock_g is not None:
            self.herbs_edit_lineEdit_stock.setText(str(self.original_stock_g))
        self.formLayout.setWidget(3, QtWidgets.QFormLayout.SpanningRole, self.herbs_edit_lineEdit_stock)

        # 最小單位
        self.label_4 = QtWidgets.QLabel(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label_4.setFont(font)
        self.label_4.setObjectName("label_4")
        self.label_4.setText("最小單位 (斤) (必填)")
        self.formLayout.setWidget(6, QtWidgets.QFormLayout.LabelRole, self.label_4)
        self.herbs_edit_lineEdit_minimum_unit = QtWidgets.QLineEdit(self)
        self.herbs_edit_lineEdit_minimum_unit.setMinimumSize(QtCore.QSize(0, 40))
        self.herbs_edit_lineEdit_minimum_unit.setMaximumSize(QtCore.QSize(16777215, 16777215))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.herbs_edit_lineEdit_minimum_unit.setFont(font)
        self.herbs_edit_lineEdit_minimum_unit.setObjectName("herbs_edit_lineEdit_minimum_unit")
        self.herbs_edit_lineEdit_minimum_unit.setText(str(self.original_minimum_unit))
        self.formLayout.setWidget(7, QtWidgets.QFormLayout.SpanningRole, self.herbs_edit_lineEdit_minimum_unit)

        self.herbs_edit_buttonBox.accepted.connect(self.accept)
        self.herbs_edit_buttonBox.rejected.connect(self.reject)
        QtCore.QMetaObject.connectSlotsByName(self)

    def accept(self):
        edited_name = self.herbs_edit_lineEdit_name.text()
        edited_stock_g = self.herbs_edit_lineEdit_stock.text()
        edited_cost_catty = self.herbs_edit_lineEdit_cost.text()
        edited_minimum_unit = self.herbs_edit_lineEdit_minimum_unit.text()
        error_message = QtWidgets.QMessageBox()
        error_message.setIcon(QtWidgets.QMessageBox.Critical)
        error_message.setText("請輸入藥材名稱！")
        error_message.setWindowTitle("錯誤")
        edited_stock_g_check = False
        edited_cost_catty_check = False
        if edited_name is '':
            error_message.exec()
            return
        else:
            QApplication.setOverrideCursor(QtCore.Qt.WaitCursor)
            # 檢查是否跟其他藥材重複
            if edited_name != self.original_name:
                cursor.execute('SELECT * FROM herbs WHERE name = ?', (edited_name,))
                conn.commit()
                if len(cursor.fetchall()) != 0:
                    error_message.setText("藥材重複！")
                    error_message.exec()
                    return
            # 檢查是否為數字
            if edited_stock_g is not '':
                try:
                    herb_stock_g = float(edited_stock_g)
                    edited_stock_g_check = True
                except ValueError:
                    error_message.setText("請輸入數字！")
                    error_message.exec()
                    return
            if edited_cost_catty is not '':
                try:
                    edited_cost_catty = int(edited_cost_catty)
                    edited_cost_money = float(edited_cost_catty) / 160
                    edited_cost_catty_check = True
                except ValueError:
                    error_message.setText("請輸入數字！")
                    error_message.exec()
                    return
            # 開始更新資料庫
            if edited_stock_g_check is True:
                if edited_cost_catty_check is True:
                    update_query = 'UPDATE herbs ' \
                                   'SET name = ?, stock_g = ?, cost_per_catty = ?, cost_per_money = ?' \
                                   ', minimum_unit = ? WHERE name = ?'
                    cursor.execute(update_query, (edited_name, edited_stock_g, edited_cost_catty
                                                  , edited_cost_money, edited_minimum_unit, self.original_name))
                else:
                    update_query = 'UPDATE herbs ' \
                                   'SET name = ?, stock_g = ?, cost_per_catty = ?, cost_per_money = ?' \
                                   ', minimum_unit = ? WHERE name = ?'
                    cursor.execute(update_query, (edited_name, edited_stock_g, None, None
                                                  , edited_minimum_unit, self.original_name))
            else:
                if edited_cost_catty_check is True:
                    update_query = 'UPDATE herbs ' \
                                   'SET name = ?, stock_g = ?, cost_per_catty = ?, cost_per_money = ?' \
                                   ', minimum_unit = ? WHERE name = ?'
                    cursor.execute(update_query, (edited_name, 0, edited_cost_catty, edited_cost_money
                                                  , edited_minimum_unit, self.original_name))
                else:
                    update_query = 'UPDATE herbs ' \
                                   'SET name = ?, stock_g = ?, cost_per_catty = ?, cost_per_money = ?' \
                                   ', minimum_unit = ? WHERE name = ?'
                    cursor.execute(update_query,
                                   (edited_name, 0, None, None, edited_minimum_unit, self.original_name))
            conn.commit()
            cursor.execute('SELECT id FROM herbs \
                WHERE name = ?', (edited_name,))
            conn.commit()
            herbs_id = cursor.fetchone()[0]
            # 選取所有被影響的湯藥
            cursor.execute('SELECT m.id \
                FROM meds AS m, meds_ingredient AS mi \
                WHERE mi.meds_id = m.id AND mi.herbs_id = ?', (herbs_id, ))
            conn.commit()
            result = cursor.fetchall()
            if len(result) != 0:
                for row in result:
                    meds_id = row[0]
                    cursor.execute('SELECT m.id AS meds_id, mi.herbs_id, h.cost_per_catty, mi.amount_g \
                        FROM meds AS m, meds_ingredient AS mi, herbs AS h \
                        WHERE mi.meds_id = m.id AND mi.herbs_id = h.id AND m.id = ?', (meds_id,))
                    conn.commit()
                    result2 = cursor.fetchall()
                    meds_cost_pack = 0
                    for ingredient in result2:
                        herbs_cost_per_catty = ingredient[2]
                        herbs_amount_g = ingredient[3]
                        meds_cost_pack += round((herbs_cost_per_catty / 600) * herbs_amount_g, 4)
                    cursor.execute('UPDATE meds SET cost_pack = ? WHERE id = ?', (meds_cost_pack, meds_id))
                    conn.commit()
            QApplication.setOverrideCursor(QtCore.Qt.ArrowCursor)
            super(Ui_Herbs_EditDialog, self).accept()


class Ui_Herbs_PurchaseDialog(QtWidgets.QDialog):

    def __init__(self):
        super(Ui_Herbs_PurchaseDialog, self).__init__()

        self.result = '\n'

        self.setObjectName("Ui_Herbs_PurchaseDialog")
        self.setWindowTitle("進貨")
        self.resize(800, 550)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.setFont(font)
        self.gridLayout = QtWidgets.QGridLayout(self)
        self.gridLayout.setObjectName("gridLayout")
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")

        self.purchase_label_search = QtWidgets.QLabel(self)
        self.purchase_label_search.setObjectName("purchase_label_search")
        self.purchase_label_search.setText("搜尋：")
        self.horizontalLayout.addWidget(self.purchase_label_search)

        # 搜尋欄
        self.purchase_lineEdit_search = QtWidgets.QLineEdit(self)
        self.purchase_lineEdit_search.setMinimumSize(QtCore.QSize(0, 0))
        self.purchase_lineEdit_search.setObjectName("purchase_lineEdit_search")
        self.purchase_lineEdit_search.textChanged.connect(self.search)
        self.horizontalLayout.addWidget(self.purchase_lineEdit_search)

        self.gridLayout.addLayout(self.horizontalLayout, 0, 0, 1, 2)

        # 湯藥表格
        self.purchase_tableWidget = QtWidgets.QTableWidget(self)
        self.purchase_tableWidget.setMinimumSize(QtCore.QSize(240, 0))
        self.purchase_tableWidget.setObjectName("purchase_tableWidget")
        self.purchase_tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.purchase_tableWidget.setColumnCount(2)
        self.purchase_tableWidget.setRowCount(0)
        self.purchase_tableWidget.setHorizontalHeaderLabels(['湯藥名稱', '最低庫存(包)'])
        # 從資料庫書輸入湯藥資料
        cursor.execute('SELECT name FROM meds')
        conn.commit()
        result = cursor.fetchall()
        for row_number, row_data in enumerate(result):
            self.purchase_tableWidget.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                item = QtWidgets.QTableWidgetItem(str(data))
                if column_number != 1:
                    item.setFlags(QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsEnabled)
                self.purchase_tableWidget.setItem(row_number, column_number, item)
                self.purchase_tableWidget.setItem(row_number, column_number+1, QtWidgets.QTableWidgetItem(str(40)))
        self.purchase_tableWidget.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.purchase_tableWidget.itemSelectionChanged.connect(self.select_med)
        self.purchase_tableWidget.cellChanged.connect(self.change_num)
        self.gridLayout.addWidget(self.purchase_tableWidget, 1, 0, 2, 1)

        self.purchase_detail_scrollArea = QtWidgets.QScrollArea(self)
        self.purchase_detail_scrollArea.setMinimumSize(QtCore.QSize(225, 425))
        self.purchase_detail_scrollArea.setWidgetResizable(True)
        self.purchase_detail_scrollArea.setObjectName("purchase_detail_scrollArea")
        self.scrollAreaWidgetContents = QtWidgets.QWidget()
        self.scrollAreaWidgetContents.setGeometry(QtCore.QRect(0, 0, 225, 425))
        self.scrollAreaWidgetContents.setObjectName("scrollAreaWidgetContents_2")
        self.scrollArea_Layout = QtWidgets.QGridLayout(self.scrollAreaWidgetContents)
        self.purchase_label_detail = QtWidgets.QLabel(self.scrollAreaWidgetContents)
        self.purchase_label_detail.setGeometry(QtCore.QRect(0, 0, 131, 61))
        self.purchase_label_detail.setObjectName("purchase_label_detail")
        self.purchase_label_detail.setAlignment(QtCore.Qt.AlignLeading | QtCore.Qt.AlignLeft | QtCore.Qt.AlignTop)
        self.purchase_label_detail.setMargin(5)
        self.scrollArea_Layout.addWidget(self.purchase_label_detail)
        self.purchase_detail_scrollArea.setWidget(self.scrollAreaWidgetContents)
        self.gridLayout.addWidget(self.purchase_detail_scrollArea, 1, 1, 2, 1)

        self.purchase_label_total_money = QtWidgets.QLabel(self)
        self.purchase_label_total_money.setMaximumSize(QtCore.QSize(16777215, 50))
        self.purchase_label_total_money.setObjectName("purchase_label_total_money")
        self.purchase_label_total_money.setMargin(10)
        self.gridLayout.addWidget(self.purchase_label_total_money, 2, 2, 1, 1)

        self.purchase_buttonBox = QtWidgets.QDialogButtonBox(self)
        self.purchase_buttonBox.setMinimumSize(QtCore.QSize(0, 50))
        self.purchase_buttonBox.setOrientation(QtCore.Qt.Horizontal)
        self.purchase_buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.Cancel|QtWidgets.QDialogButtonBox.Ok)
        self.purchase_buttonBox.setObjectName("purchase_buttonBox")
        self.gridLayout.addWidget(self.purchase_buttonBox, 3, 0, 1, 3)

        self.purchase_total_scrollArea = QtWidgets.QScrollArea(self)
        self.purchase_total_scrollArea.setMinimumSize(QtCore.QSize(300, 0))
        self.purchase_total_scrollArea.setWidgetResizable(True)
        self.purchase_total_scrollArea.setObjectName("purchase_total_scrollArea")
        self.scrollAreaWidgetContents_2 = QtWidgets.QWidget()
        self.scrollAreaWidgetContents_2.setGeometry(QtCore.QRect(0, 0, 298, 412))
        self.scrollAreaWidgetContents_2.setObjectName("scrollAreaWidgetContents")
        self.scrollArea_Layout_2 = QtWidgets.QGridLayout(self.scrollAreaWidgetContents_2)
        self.purchase_label_total = QtWidgets.QLabel(self.scrollAreaWidgetContents_2)
        self.purchase_label_total.setGeometry(QtCore.QRect(10, 0, 131, 61))
        self.purchase_label_total.setObjectName("purchase_label_total")
        self.purchase_label_total.setText("TextLabel")
        self.purchase_label_total.setAlignment(QtCore.Qt.AlignLeading | QtCore.Qt.AlignLeft | QtCore.Qt.AlignTop)
        self.purchase_label_total.setMargin(5)
        self.scrollArea_Layout_2.addWidget(self.purchase_label_total)
        self.purchase_total_scrollArea.setWidget(self.scrollAreaWidgetContents_2)
        self.set_total_text()

        self.gridLayout.addWidget(self.purchase_total_scrollArea, 0, 2, 2, 1)

        self.purchase_buttonBox.accepted.connect(self.accept)
        self.purchase_buttonBox.rejected.connect(self.reject)

    def search(self):
        columnOfInterest = 0  # 只找第一欄
        valueOfInterest = self.purchase_lineEdit_search.text()
        if valueOfInterest == '':
            self.purchase_tableWidget.clearSelection()
        else:
            for rowIndex in range(self.purchase_tableWidget.rowCount()):
                twItem = self.purchase_tableWidget.item(rowIndex, columnOfInterest)
                if valueOfInterest in twItem.text():
                    self.purchase_tableWidget.selectRow(rowIndex)

    def select_med(self):
        try:
            selected_row_name_text = self.purchase_tableWidget.selectedItems()[0].text()
            selected_row_num_text = self.purchase_tableWidget.selectedItems()[1].text()
            cursor.execute('SELECT h.name, mi.amount_g, h.stock_g, h.minimum_unit \
                FROM meds AS m, meds_ingredient AS mi, herbs AS h \
                WHERE mi.meds_id = m.id AND mi.herbs_id = h.id AND m.name = ?', (selected_row_name_text,))
            conn.commit()
            result = cursor.fetchall()
            ingredient_text = selected_row_name_text + '\n\n'
            i = 1
            for row in result:
                herb_name = row[0]
                use_amount = row[1]
                herb_stock = row[2]
                herb_minimum_unit = row[3]
                total_use_amount = int(selected_row_num_text) * use_amount
                if herb_stock < total_use_amount:
                    lack = total_use_amount - herb_stock
                    need_catty = math.ceil(lack / (600 * herb_minimum_unit)) * herb_minimum_unit
                    ingredient_text += str(i) + '. ' + herb_name + ' ' + str(need_catty) + '斤\n' \
                        '    (尚缺 ' + str(lack) + 'g)\n'
                    i += 1
            self.purchase_label_detail.setText(ingredient_text)
        except IndexError:
            return

    def change_num(self, row, col):
        med_num_text = self.purchase_tableWidget.item(row, col).text()
        try:
            med_num = int(med_num_text)
            self.select_med()
            self.set_total_text()
        except ValueError:
            error_message = QtWidgets.QMessageBox()
            error_message.setIcon(QtWidgets.QMessageBox.Critical)
            error_message.setText("請輸入數字！")
            error_message.setWindowTitle("錯誤")
            error_message.exec()
            self.purchase_tableWidget.item(row, col).setText('40')

    def set_total_text(self):
        self.result = '\n'
        total_text = '總計：\n\n'
        total_money = 0
        ingredient_total_use = {}
        ingredient_stock = {}
        ingredient_cost_per_catty = {}
        ingredient_minimum_unit = {}
        for row in range(self.purchase_tableWidget.rowCount()):
            med_name = self.purchase_tableWidget.item(row, 0).text()
            med_num_text = self.purchase_tableWidget.item(row, 1).text()
            cursor.execute('SELECT h.name, mi.amount_g, h.stock_g, h.cost_per_catty, h.minimum_unit \
                FROM meds AS m, meds_ingredient AS mi, herbs AS h \
                WHERE mi.meds_id = m.id AND mi.herbs_id = h.id AND m.name = ?', (med_name,))
            conn.commit()
            result = cursor.fetchall()
            for row_2 in result:
                herb_name = row_2[0]
                med_use_amount = row_2[1] * int(med_num_text)
                herb_stock = row_2[2]
                herb_cost_per_catty = row_2[3]
                herb_minimum_unit = row_2[4]
                if herb_name in ingredient_total_use:
                    ingredient_total_use[herb_name] += med_use_amount
                else:
                    ingredient_total_use[herb_name] = med_use_amount
                ingredient_stock[herb_name] = herb_stock
                ingredient_cost_per_catty[herb_name] = herb_cost_per_catty
                ingredient_minimum_unit[herb_name] = herb_minimum_unit
        i = 1
        for name, amount in ingredient_total_use.items():
            if ingredient_stock[name] < amount:
                lack = amount - ingredient_stock[name]
                need_catty = math.ceil(lack / (600 * ingredient_minimum_unit[name])) * ingredient_minimum_unit[name]
                total_text += str(i) + '. ' + name + ' ' + str(need_catty) + '斤\n' \
                    '    (尚缺 ' + str(lack) + 'g)\n'
                self.result += str(i) + '. ' + name + ' ' + str(need_catty) + '斤\n'
                total_money += (ingredient_cost_per_catty[name] * need_catty)
                i += 1
        self.purchase_label_total.setText(total_text)
        self.purchase_label_total_money.setText('總計：' + str(total_money) + '元')

    def accept(self):

        if self.result == '\n':
            super(Ui_Herbs_PurchaseDialog, self).accept()
            return

        # 檢查網路連線
        if self.isConnected() is False:
            error_message = QtWidgets.QMessageBox()
            error_message.setIcon(QtWidgets.QMessageBox.Critical)
            error_message.setText("無網路連線！")
            error_message.setWindowTitle("錯誤")
            error_message.exec()
            return

        # 輸入歷史紀錄
        QApplication.setOverrideCursor(QtCore.Qt.WaitCursor)
        current_datetime = datetime.now()
        cursor.execute('INSERT OR IGNORE INTO history (action_name, datetime)'
                       'VALUES (?, ?)', ('進貨', current_datetime))
        conn.commit()
        history_id = cursor.lastrowid
        # 輸入歷史紀錄詳細內容
        ingredient_total_use = {}
        ingredient_stock = {}
        ingredient_id = {}
        ingredient_minimum_unit = {}
        for row in range(self.purchase_tableWidget.rowCount()):
            med_name = self.purchase_tableWidget.item(row, 0).text()
            med_num_text = self.purchase_tableWidget.item(row, 1).text()
            cursor.execute('SELECT h.name, mi.amount_g, h.stock_g, h.id, h.minimum_unit \
                FROM meds AS m, meds_ingredient AS mi, herbs AS h \
                WHERE mi.meds_id = m.id AND mi.herbs_id = h.id AND m.name = ?', (med_name,))
            conn.commit()
            result = cursor.fetchall()
            for row_2 in result:
                herb_name = row_2[0]
                med_use_amount = row_2[1] * int(med_num_text)
                herb_stock = row_2[2]
                herb_id = row_2[3]
                herb_minimum_unit = row_2[4]
                if herb_name in ingredient_total_use:
                    ingredient_total_use[herb_name] += med_use_amount
                else:
                    ingredient_total_use[herb_name] = med_use_amount
                ingredient_stock[herb_name] = herb_stock
                ingredient_id[herb_name] = herb_id
                ingredient_minimum_unit[herb_name] = herb_minimum_unit
        for name, amount in ingredient_total_use.items():
            if ingredient_stock[name] < amount:
                lack = amount - ingredient_stock[name]
                herb_id = ingredient_id[name]
                need_catty = math.ceil(lack / (600 * ingredient_minimum_unit[name])) * ingredient_minimum_unit[name]
                cursor.execute('INSERT OR IGNORE INTO history_detail (history_id, herbs_id, herbs_name, amount_catty)'
                               'VALUES (?, ?, ?, ?)', (history_id, herb_id, name, need_catty))
                conn.commit()

        # 傳送到line
        url = "https://notify-api.line.me/api/notify"
        headers = {
            "Authorization": "Bearer " + line_notify_token,
            "Content-Type": "application/x-www-form-urlencoded"
        }
        params = {'message': self.result}

        try:
            requests.post(url, headers=headers, params=params, verify=False)
        except Exception:
            text_file = open("Error_text.txt", "w")
            text_file.write(traceback.format_exc())
            text_file.close()

        QApplication.setOverrideCursor(QtCore.Qt.ArrowCursor)
        super(Ui_Herbs_PurchaseDialog, self).accept()

    def isConnected(self):
        try:
            r = requests.get("https://www.google.com/", timeout=5, verify=False)
        except requests.exceptions.ConnectionError:
            text_file = open("Error_text.txt", "w")
            text_file.write(traceback.format_exc())
            text_file.close()
            return False
        except Exception:
            text_file = open("Error_text.txt", "w")
            text_file.write(traceback.format_exc())
            text_file.close()


class Ui_Meds(QtWidgets.QMainWindow):

    def __init__(self):
        super(Ui_Meds, self).__init__()
        self.setupUi(self)

    def setupUi(self, MainWindow):
        MainWindow.setObjectName("Ui_Meds")
        MainWindow.resize(800, 600)
        MainWindow.setWindowTitle("湯藥管理")
        self.centralwidget = QtWidgets.QWidget(self)
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout = QtWidgets.QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName("gridLayout")
        self.verticalLayout = QtWidgets.QVBoxLayout()
        self.verticalLayout.setSpacing(10)
        self.verticalLayout.setObjectName("verticalLayout")

        # 新增湯藥按鈕
        self.meds_b_insert = QtWidgets.QPushButton(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_b_insert.setFont(font)
        self.meds_b_insert.setObjectName("meds_b_insert")
        self.meds_b_insert.setText("新增湯藥")
        self.verticalLayout.addWidget(self.meds_b_insert)
        self.meds_b_insert.clicked.connect(self.show_ui_meds_insert)

        # 編輯湯藥按鈕
        self.meds_b_edit = QtWidgets.QPushButton(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_b_edit.setFont(font)
        self.meds_b_edit.setObjectName("meds_b_edit")
        self.meds_b_edit.setText("編輯湯藥")
        self.verticalLayout.addWidget(self.meds_b_edit)
        self.meds_b_edit.clicked.connect(self.show_ui_meds_edit)

        # 刪除湯藥按鈕
        self.meds_b_delete = QtWidgets.QPushButton(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_b_delete.setFont(font)
        self.meds_b_delete.setObjectName("meds_b_delete")
        self.meds_b_delete.setText("刪除湯藥")
        self.verticalLayout.addWidget(self.meds_b_delete)
        self.meds_b_delete.clicked.connect(self.delete_meds_check)

        # 煎煮按鈕
        self.meds_b_cook = QtWidgets.QPushButton(self.centralwidget)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_b_cook.setFont(font)
        self.meds_b_cook.setObjectName("meds_b_cook")
        self.meds_b_cook.setText("煎煮")
        self.verticalLayout.addWidget(self.meds_b_cook)
        self.meds_b_cook.clicked.connect(self.cook_meds_check)

        # 關閉按鈕
        self.meds_b_exit = QtWidgets.QPushButton(self.centralwidget)
        self.meds_b_exit.setMinimumSize(QtCore.QSize(180, 0))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_b_exit.setFont(font)
        self.meds_b_exit.setObjectName("meds_b_exit")
        self.meds_b_exit.setText("關閉")
        self.meds_b_exit.clicked.connect(self.close)
        self.verticalLayout.addWidget(self.meds_b_exit)

        self.gridLayout.addLayout(self.verticalLayout, 0, 1, 1, 1)
        self.verticalLayout_2 = QtWidgets.QVBoxLayout()
        self.verticalLayout_2.setObjectName("verticalLayout_2")

        # 湯藥表格
        self.meds_tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.meds_tableWidget.setMinimumSize(QtCore.QSize(0, 300))
        self.meds_tableWidget.setObjectName("meds_tableWidget")
        self.meds_tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.meds_tableWidget.setColumnCount(4)
        self.meds_tableWidget.setRowCount(0)
        self.meds_tableWidget.setHorizontalHeaderLabels(['湯藥名稱', '庫存(包)', '成本/包', '售價/包'])
        # 從資料庫書輸入湯藥資料
        cursor.execute('SELECT name, stock_pack, cost_pack, price_pack FROM meds')
        conn.commit()
        result = cursor.fetchall()
        for row_number, row_data in enumerate(result):
            self.meds_tableWidget.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                item = QtWidgets.QTableWidgetItem(str(data))
                if column_number != 1:
                    item.setFlags(QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsEnabled)
                self.meds_tableWidget.setItem(row_number, column_number, item)
        self.meds_tableWidget.cellChanged.connect(self.edit_tableWidget_stock)
        self.meds_tableWidget.itemSelectionChanged.connect(self.row_selected_changed)
        self.meds_tableWidget.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.verticalLayout_2.addWidget(self.meds_tableWidget)

        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")

        self.meds_scrollArea = QtWidgets.QScrollArea(self.centralwidget)
        self.meds_scrollArea.setWidgetResizable(True)
        self.meds_scrollArea.setObjectName("meds_scrollArea")
        self.meds_scrollArea_WidgetContents = QtWidgets.QWidget()
        self.meds_scrollArea_WidgetContents.setGeometry(QtCore.QRect(0, 0, 585, 243))
        self.meds_scrollArea_Layout = QtWidgets.QGridLayout(self.meds_scrollArea_WidgetContents)
        self.meds_label_detail = QtWidgets.QLabel(self.meds_scrollArea_WidgetContents)
        self.meds_label_detail.setGeometry(QtCore.QRect(0, 0, 585, 243))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_label_detail.setFont(font)
        self.meds_label_detail.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignTop)
        self.meds_label_detail.setMargin(5)
        self.meds_label_detail.setObjectName("meds_label_detail")
        self.meds_scrollArea_Layout.addWidget(self.meds_label_detail)
        self.meds_scrollArea.setWidget(self.meds_scrollArea_WidgetContents)
        self.horizontalLayout.addWidget(self.meds_scrollArea)

        self.meds_scrollArea2 = QtWidgets.QScrollArea(self.centralwidget)
        self.meds_scrollArea2.setWidgetResizable(True)
        self.meds_scrollArea2.setObjectName("meds_scrollArea2")
        self.meds_scrollArea_WidgetContents2 = QtWidgets.QWidget()
        self.meds_scrollArea_WidgetContents2.setGeometry(QtCore.QRect(0, 0, 585, 243))
        self.meds_scrollArea_Layout2 = QtWidgets.QGridLayout(self.meds_scrollArea_WidgetContents2)
        self.meds_label_detail2 = QtWidgets.QLabel(self.meds_scrollArea_WidgetContents2)
        self.meds_label_detail2.setGeometry(QtCore.QRect(0, 0, 585, 243))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_label_detail2.setFont(font)
        self.meds_label_detail2.setAlignment(QtCore.Qt.AlignLeading | QtCore.Qt.AlignLeft | QtCore.Qt.AlignTop)
        self.meds_label_detail2.setMargin(5)
        self.meds_label_detail2.setObjectName("meds_label_detail2")
        self.meds_scrollArea_Layout2.addWidget(self.meds_label_detail2)
        self.meds_scrollArea2.setWidget(self.meds_scrollArea_WidgetContents2)
        self.horizontalLayout.addWidget(self.meds_scrollArea2)
        self.verticalLayout_2.addLayout(self.horizontalLayout)

        self.gridLayout.addLayout(self.verticalLayout_2, 0, 0, 1, 1)
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QtWidgets.QStatusBar(self)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

    # 新增湯藥按鈕 - 呼叫新增湯藥視窗
    def show_ui_meds_insert(self):
        self.ui_meds_insertDialog = Ui_Meds_InsertDialog()
        if self.ui_meds_insertDialog.exec() == QtWidgets.QDialog.Accepted:
            self.setupUi(self)
            self.meds_tableWidget.scrollToBottom()

    # 編輯湯藥按鈕 - 呼叫編輯湯藥視窗
    def show_ui_meds_edit(self):
        try:
            selected_row_text = self.meds_tableWidget.selectedItems()[0].text()
            ui_meds_editDialog = Ui_Meds_EditDialog(selected_row_text)
            if ui_meds_editDialog.exec() == QtWidgets.QDialog.Accepted:
                self.setupUi(self)
        except IndexError:
            pass

    # 刪除湯藥按鈕
    def delete_meds_check(self):
        try:
            selected_row_text = self.meds_tableWidget.selectedItems()[0].text()
            check_text = '刪除 ' + selected_row_text + '？'
            delete_check_message = QtWidgets.QMessageBox()
            delete_check_message.setIcon(QtWidgets.QMessageBox.Question)
            delete_check_message.setWindowTitle('刪除湯藥')
            delete_check_message.setText(check_text)
            delete_check_message.setStandardButtons(QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.Cancel)
            delete_check_message.setDefaultButton(QtWidgets.QMessageBox.Cancel)
            delete_check_message.button(QtWidgets.QMessageBox.Yes).setText('確定')
            delete_check_message.button(QtWidgets.QMessageBox.Cancel).setText('取消')
            reply = delete_check_message.exec()
            if reply == QtWidgets.QMessageBox.Yes:
                cursor.execute('SELECT id FROM meds WHERE name = ?', (selected_row_text,))
                conn.commit()
                result = cursor.fetchone()
                meds_id = result[0]
                cursor.execute('DELETE FROM meds_ingredient WHERE meds_id = ?', (meds_id, ))
                conn.commit()
                cursor.execute('DELETE FROM meds WHERE id = ?', (meds_id, ))
                conn.commit()
                self.setupUi(self)
        except IndexError:
            pass

    # 煎煮按鈕
    def cook_meds_check(self):
        try:
            selected_meds = self.meds_tableWidget.selectedItems()[0].text()
            ui_cook = Ui_Meds_CookDialog(selected_meds)
            if ui_cook.exec() == QtWidgets.QDialog.Accepted:
                self.setupUi(self)
        except IndexError:
            pass

    # 選取湯藥 - 顯示湯藥詳細資料
    def row_selected_changed(self):
        try:
            selected_row_name_text = self.meds_tableWidget.selectedItems()[0].text()
            selected_row_stock_text = self.meds_tableWidget.selectedItems()[1].text()
            selected_row_cost_pack_text = self.meds_tableWidget.selectedItems()[2].text()
            selected_row_price_pack_text = self.meds_tableWidget.selectedItems()[3].text()
            cursor.execute('SELECT h.name, mi.amount_g, h.stock_g \
                            FROM meds AS m, meds_ingredient AS mi, herbs AS h \
                            WHERE mi.meds_id = m.id AND mi.herbs_id = h.id AND m.name = ?', (selected_row_name_text,))
            conn.commit()
            result = cursor.fetchall()
            ingredient_text = ''
            available_pack = 0
            for num, row in enumerate(result):
                herb_name = row[0]
                use_amount = row[1]
                herb_stock = row[2]
                if use_amount == 0:
                    available_pack = 0
                else:
                    if num == 0:
                        available_pack = herb_stock / use_amount
                    available_pack_temp = herb_stock / use_amount
                    if available_pack_temp < available_pack:
                        available_pack = available_pack_temp
                ingredient_text += (str(num+1) + '. ' + herb_name + '：' + str(use_amount) + 'g\n')
            self.meds_label_detail.setText('湯藥名稱：' + selected_row_name_text + '\n' +
                                           '庫存：' + selected_row_stock_text + '包\n' +
                                           '成本：' + selected_row_cost_pack_text + '元/包\n' +
                                           '售價：' + selected_row_price_pack_text + '元/包\n')
            self.meds_label_detail2.setText('成份：\n' + ingredient_text +
                                            '可煮' + str(int(available_pack)) + '包')
        except IndexError:
            return

    # 編輯湯藥表格
    def edit_tableWidget_stock(self, row, col):
        stock_text = self.meds_tableWidget.item(row, col).text()
        meds_name = self.meds_tableWidget.item(row, 0).text()
        try:
            stock_float = float(stock_text)
            cursor.execute('UPDATE meds SET stock_pack = ? WHERE name = ?', (stock_float, meds_name))
            conn.commit()
        except ValueError:
            error_message = QtWidgets.QMessageBox()
            error_message.setIcon(QtWidgets.QMessageBox.Critical)
            error_message.setText("請輸入數字！")
            error_message.setWindowTitle("錯誤")
            error_message.exec()


class Ui_Meds_InsertDialog(QtWidgets.QDialog):

    def __init__(self):
        super(Ui_Meds_InsertDialog, self).__init__()
        self.setObjectName("Ui_Meds_InsertDialog")
        self.setWindowTitle("新增湯藥")
        self.resize(400, 650)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.setFont(font)
        self.gridLayout = QtWidgets.QGridLayout(self)
        self.gridLayout.setObjectName("gridLayout")

        # 湯藥售價
        self.meds_insert_lineEdit_price = QtWidgets.QLineEdit(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_insert_lineEdit_price.setFont(font)
        self.meds_insert_lineEdit_price.setObjectName("meds_insert_lineEdit_price")
        self.gridLayout.addWidget(self.meds_insert_lineEdit_price, 7, 0, 1, 4)

        self.label_3 = QtWidgets.QLabel(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label_3.setFont(font)
        self.label_3.setObjectName("label_3")
        self.label_3.setText("售價 (包)")
        self.gridLayout.addWidget(self.label_3, 6, 0, 1, 4)

        # 湯藥庫存
        self.meds_insert_spinBox_stock = QtWidgets.QSpinBox(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_insert_spinBox_stock.setFont(font)
        self.meds_insert_spinBox_stock.setObjectName("meds_insert_spinBox_stock")
        self.meds_insert_spinBox_stock.setMaximum(1000)
        self.gridLayout.addWidget(self.meds_insert_spinBox_stock, 4, 0, 1, 4)

        self.label = QtWidgets.QLabel(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label.setText("湯藥名稱")
        self.gridLayout.addWidget(self.label, 0, 0, 1, 4)

        # 確定、取消按鈕
        self.meds_insert_buttonBox = QtWidgets.QDialogButtonBox(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_insert_buttonBox.setFont(font)
        self.meds_insert_buttonBox.setOrientation(QtCore.Qt.Horizontal)
        self.meds_insert_buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.Cancel|QtWidgets.QDialogButtonBox.Ok)
        self.meds_insert_buttonBox.setObjectName("meds_insert_buttonBox")
        self.meds_insert_buttonBox.button(QtWidgets.QDialogButtonBox.Ok).setText('確定')
        self.meds_insert_buttonBox.button(QtWidgets.QDialogButtonBox.Cancel).setText('取消')
        self.gridLayout.addWidget(self.meds_insert_buttonBox, 12, 0, 1, 4)

        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")

        # 選擇成份藥材按鈕
        self.meds_insert_b_insert = QtWidgets.QPushButton(self)
        self.meds_insert_b_insert.setMinimumSize(QtCore.QSize(0, 0))
        self.meds_insert_b_insert.setMaximumSize(QtCore.QSize(40, 16777215))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_insert_b_insert.setFont(font)
        self.meds_insert_b_insert.setObjectName("meds_insert_b_insert")
        self.meds_insert_b_insert.setText("+")
        self.meds_insert_b_insert.clicked.connect(self.insert_pushButton)
        self.horizontalLayout.addWidget(self.meds_insert_b_insert)

        # 刪除成份藥材按鈕
        self.meds_insert_b_delete = QtWidgets.QPushButton(self)
        self.meds_insert_b_delete.setMaximumSize(QtCore.QSize(40, 16777215))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_insert_b_delete.setFont(font)
        self.meds_insert_b_delete.setObjectName("meds_insert_b_delete")
        self.meds_insert_b_delete.setText("-")
        self.meds_insert_b_delete.clicked.connect(self.delete_pushButton)
        self.horizontalLayout.addWidget(self.meds_insert_b_delete)

        self.gridLayout.addLayout(self.horizontalLayout, 9, 3, 1, 1)

        # 已選擇藥材表格
        self.meds_insert_tableWidget = QtWidgets.QTableWidget(self)
        self.meds_insert_tableWidget.setObjectName("meds_insert_tableWidget")
        self.meds_insert_tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.meds_insert_tableWidget.setColumnCount(2)
        self.meds_insert_tableWidget.setRowCount(0)
        self.meds_insert_tableWidget.setHorizontalHeaderLabels(['藥材名稱', '用量 (g)'])
        self.meds_insert_tableWidget.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.gridLayout.addWidget(self.meds_insert_tableWidget, 11, 0, 1, 4)

        # 湯藥名稱
        self.meds_insert_lineEdit_name = QtWidgets.QLineEdit(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_insert_lineEdit_name.setFont(font)
        self.meds_insert_lineEdit_name.setObjectName("meds_insert_lineEdit_name")
        self.gridLayout.addWidget(self.meds_insert_lineEdit_name, 2, 0, 1, 4)

        self.label_2 = QtWidgets.QLabel(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label_2.setFont(font)
        self.label_2.setObjectName("label_2")
        self.label_2.setText("庫存 (包)")
        self.gridLayout.addWidget(self.label_2, 3, 0, 1, 4)
        self.label_4 = QtWidgets.QLabel(self)
        self.label_4.setObjectName("label_4")
        self.label_4.setText("成份")
        self.gridLayout.addWidget(self.label_4, 9, 1, 1, 1)

        spacerItem = QtWidgets.QSpacerItem(700, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout.addItem(spacerItem, 9, 2, 1, 1)

        self.meds_insert_buttonBox.accepted.connect(self.accept)
        self.meds_insert_buttonBox.rejected.connect(self.reject)

    def insert_pushButton(self):
        select_herbs = Ui_Meds_Select_Herbs_Dialog()
        if select_herbs.exec() == QtWidgets.QDialog.Accepted:
            selected_herbs_name = select_herbs.herbs_name
            row_position = self.meds_insert_tableWidget.rowCount()
            # 檢查是否重複
            if row_position > 0:
                for row in range(row_position):
                    herbs_name = self.meds_insert_tableWidget.item(row, 0).text()
                    if selected_herbs_name == herbs_name:
                        error_message = QtWidgets.QMessageBox()
                        error_message.setIcon(QtWidgets.QMessageBox.Critical)
                        error_message.setText("藥材重複！")
                        error_message.setWindowTitle("錯誤")
                        error_message.exec()
                        return
            self.meds_insert_tableWidget.insertRow(row_position)
            item_name = QtWidgets.QTableWidgetItem(selected_herbs_name)
            item_name.setFlags(QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsEnabled)
            self.meds_insert_tableWidget.setItem(row_position, 0, item_name)
            item_amount = QtWidgets.QTableWidgetItem('0')
            self.meds_insert_tableWidget.setItem(row_position, 1, item_amount)

    def delete_pushButton(self):
        index = self.meds_insert_tableWidget.currentRow()
        self.meds_insert_tableWidget.removeRow(index)

    def accept(self):
        meds_name = self.meds_insert_lineEdit_name.text()
        meds_stock = self.meds_insert_spinBox_stock.text()
        meds_price = self.meds_insert_lineEdit_price.text()
        error_message = QtWidgets.QMessageBox()
        error_message.setIcon(QtWidgets.QMessageBox.Critical)
        error_message.setText("請輸入湯藥名稱！")
        error_message.setWindowTitle("錯誤")
        if meds_name is '':
            error_message.exec()
            return
        # 檢查是否重複
        cursor.execute('SELECT * FROM meds WHERE name = ?', (meds_name,))
        conn.commit()
        if len(cursor.fetchall()) != 0:
            error_message.setText("湯藥重複！")
            error_message.exec()
            return
        meds_stock = int(meds_stock)
        # 檢查售價是否是數字
        if meds_price == '':
            meds_price = None
        else:
            try:
                meds_price = int(meds_price)
            except ValueError:
                error_message.setText("請輸入數字！")
                error_message.exec()
                return
        # 檢查成份用量是否是數字
        row_count = self.meds_insert_tableWidget.rowCount()
        for row in range(row_count):
            herbs_name = self.meds_insert_tableWidget.item(row, 0).text()
            herbs_amount = self.meds_insert_tableWidget.item(row, 1).text()
            try:
                herbs_amount = float(herbs_amount)
            except ValueError:
                error_message = QtWidgets.QMessageBox()
                error_message.setIcon(QtWidgets.QMessageBox.Critical)
                error_message.setText("成份用量請輸入數字！")
                error_message.setWindowTitle("錯誤")
                error_message.exec()
                return
        # 開始輸入資料庫
        cursor.execute('INSERT OR IGNORE INTO meds (name, stock_pack, price_pack) VALUES (?, ?, ?)',
                       (meds_name, meds_stock, meds_price))
        conn.commit()
        meds_id = cursor.lastrowid
        meds_cost_pack = 0
        for row in range(row_count):
            herbs_name = self.meds_insert_tableWidget.item(row, 0).text()
            herbs_amount = self.meds_insert_tableWidget.item(row, 1).text()
            herbs_amount_g = float(herbs_amount)
            herbs_amount_money = round(herbs_amount_g / 3.75, 4)
            cursor.execute('SELECT id, cost_per_catty FROM herbs WHERE name = ?', (herbs_name, ))
            conn.commit()
            result = cursor.fetchone()
            herbs_id = result[0]
            herbs_cost_per_catty = float(result[1])
            meds_cost_pack += round((herbs_cost_per_catty / 600) * herbs_amount_g, 4)
            cursor.execute('INSERT OR IGNORE INTO meds_ingredient (meds_id, herbs_id, amount_g, amount_money) '
                           'VALUES (?, ?, ?, ?)', (meds_id, herbs_id, herbs_amount_g, herbs_amount_money))
            conn.commit()
        cursor.execute('UPDATE meds SET cost_pack = ? WHERE id = ?', (meds_cost_pack, meds_id))
        conn.commit()
        super(Ui_Meds_InsertDialog, self).accept()


class Ui_Meds_Select_Herbs_Dialog(QtWidgets.QDialog):

    def __init__(self):
        super(Ui_Meds_Select_Herbs_Dialog, self).__init__()
        self.setObjectName("Meds_Select_Herbs_Dialog")
        self.setWindowTitle("選擇藥材")
        self.resize(450, 400)
        self.setMaximumSize(QtCore.QSize(16777211, 16777215))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.setFont(font)
        self.gridLayout = QtWidgets.QGridLayout(self)
        self.gridLayout.setObjectName("gridLayout")
        self.label = QtWidgets.QLabel(self)
        self.label.setObjectName("label")
        self.label.setText("搜尋：")
        self.gridLayout.addWidget(self.label, 0, 1, 1, 1)

        # 搜尋
        self.meds_select_herbs_lineEdit = QtWidgets.QLineEdit(self)
        self.meds_select_herbs_lineEdit.setObjectName("meds_select_herbs_lineEdit")
        self.meds_select_herbs_lineEdit.textChanged.connect(self.search)
        self.gridLayout.addWidget(self.meds_select_herbs_lineEdit, 0, 2, 1, 1)

        # 選擇藥材表格
        self.meds_select_herbs_tableWidget = QtWidgets.QTableWidget(self)
        self.meds_select_herbs_tableWidget.setObjectName("meds_select_herbs_tableWidget")
        self.meds_select_herbs_tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.meds_select_herbs_tableWidget.setColumnCount(2)
        self.meds_select_herbs_tableWidget.setRowCount(0)
        self.meds_select_herbs_tableWidget.setHorizontalHeaderLabels(['藥材名稱', '庫存 (g)'])
        self.meds_select_herbs_tableWidget.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        cursor.execute('SELECT name, stock_g FROM herbs')
        conn.commit()
        result = cursor.fetchall()
        for row_number, row_data in enumerate(result):
            self.meds_select_herbs_tableWidget.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                item = QtWidgets.QTableWidgetItem(str(data))
                item.setFlags(QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsEnabled)
                self.meds_select_herbs_tableWidget.setItem(row_number, column_number, item)
        self.gridLayout.addWidget(self.meds_select_herbs_tableWidget, 1, 1, 1, 2)

        # 確定、取消按鈕
        self.meds_select_herbs_buttonBox = QtWidgets.QDialogButtonBox(self)
        self.meds_select_herbs_buttonBox.setOrientation(QtCore.Qt.Horizontal)
        self.meds_select_herbs_buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.Cancel|QtWidgets.QDialogButtonBox.Ok)
        self.meds_select_herbs_buttonBox.setCenterButtons(False)
        self.meds_select_herbs_buttonBox.setObjectName("meds_select_herbs_buttonBox")
        self.meds_select_herbs_buttonBox.button(QtWidgets.QDialogButtonBox.Ok).setText('確定')
        self.meds_select_herbs_buttonBox.button(QtWidgets.QDialogButtonBox.Cancel).setText('取消')
        self.gridLayout.addWidget(self.meds_select_herbs_buttonBox, 2, 1, 1, 2)

        self.meds_select_herbs_buttonBox.accepted.connect(self.accept)
        self.meds_select_herbs_buttonBox.rejected.connect(self.reject)

    def search(self, text):
        self.meds_select_herbs_tableWidget.setRowCount(0)
        cursor.execute('SELECT name, stock_g FROM herbs WHERE name LIKE ?', ('%'+text+'%', ))
        conn.commit()
        result = cursor.fetchall()
        for row_number, row_data in enumerate(result):
            self.meds_select_herbs_tableWidget.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                item = QtWidgets.QTableWidgetItem(str(data))
                item.setFlags(QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsEnabled)
                self.meds_select_herbs_tableWidget.setItem(row_number, column_number, item)

    def accept(self):
        try:
            self.herbs_name = self.meds_select_herbs_tableWidget.selectedItems()[0].text()
        except IndexError:
            return
        super(Ui_Meds_Select_Herbs_Dialog, self).accept()


class Ui_Meds_EditDialog(QtWidgets.QDialog):

    def __init__(self, original_name):
        super(Ui_Meds_EditDialog, self).__init__()
        self.original_name = original_name

        self.setObjectName("Ui_Meds_EditDialog")
        self.setWindowTitle("編輯湯藥")
        self.resize(400, 650)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.setFont(font)
        self.gridLayout = QtWidgets.QGridLayout(self)
        self.gridLayout.setObjectName("gridLayout")

        # 湯藥售價
        self.meds_edit_lineEdit_price = QtWidgets.QLineEdit(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_edit_lineEdit_price.setFont(font)
        self.meds_edit_lineEdit_price.setObjectName("meds_edit_lineEdit_price")
        self.gridLayout.addWidget(self.meds_edit_lineEdit_price, 7, 0, 1, 4)

        self.label_3 = QtWidgets.QLabel(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label_3.setFont(font)
        self.label_3.setObjectName("label_3")
        self.label_3.setText("售價 (包)")
        self.gridLayout.addWidget(self.label_3, 6, 0, 1, 4)

        # 湯藥庫存
        self.meds_edit_spinBox_stock = QtWidgets.QSpinBox(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_edit_spinBox_stock.setFont(font)
        self.meds_edit_spinBox_stock.setObjectName("meds_edit_spinBox_stock")
        self.meds_edit_spinBox_stock.setMaximum(1000)
        self.gridLayout.addWidget(self.meds_edit_spinBox_stock, 4, 0, 1, 4)

        self.label = QtWidgets.QLabel(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.label.setText("湯藥名稱")
        self.gridLayout.addWidget(self.label, 0, 0, 1, 4)

        # 確定、取消按鈕
        self.meds_edit_buttonBox = QtWidgets.QDialogButtonBox(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_edit_buttonBox.setFont(font)
        self.meds_edit_buttonBox.setOrientation(QtCore.Qt.Horizontal)
        self.meds_edit_buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.Cancel|QtWidgets.QDialogButtonBox.Ok)
        self.meds_edit_buttonBox.setObjectName("meds_edit_buttonBox")
        self.meds_edit_buttonBox.button(QtWidgets.QDialogButtonBox.Ok).setText('確定')
        self.meds_edit_buttonBox.button(QtWidgets.QDialogButtonBox.Cancel).setText('取消')
        self.gridLayout.addWidget(self.meds_edit_buttonBox, 12, 0, 1, 4)

        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")

        # 選擇成份藥材按鈕
        self.meds_edit_b_insert = QtWidgets.QPushButton(self)
        self.meds_edit_b_insert.setMinimumSize(QtCore.QSize(0, 0))
        self.meds_edit_b_insert.setMaximumSize(QtCore.QSize(40, 16777215))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_edit_b_insert.setFont(font)
        self.meds_edit_b_insert.setObjectName("meds_edit_b_insert")
        self.meds_edit_b_insert.setText("+")
        self.meds_edit_b_insert.clicked.connect(self.insert_pushButton)
        self.horizontalLayout.addWidget(self.meds_edit_b_insert)

        # 刪除成份藥材按鈕
        self.meds_edit_b_delete = QtWidgets.QPushButton(self)
        self.meds_edit_b_delete.setMaximumSize(QtCore.QSize(40, 16777215))
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_edit_b_delete.setFont(font)
        self.meds_edit_b_delete.setObjectName("meds_edit_b_delete")
        self.meds_edit_b_delete.setText("-")
        self.meds_edit_b_delete.clicked.connect(self.delete_pushButton)
        self.horizontalLayout.addWidget(self.meds_edit_b_delete)

        self.gridLayout.addLayout(self.horizontalLayout, 9, 3, 1, 1)

        # 已選擇藥材表格
        self.meds_edit_tableWidget = QtWidgets.QTableWidget(self)
        self.meds_edit_tableWidget.setObjectName("meds_edit_tableWidget")
        self.meds_edit_tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.meds_edit_tableWidget.setColumnCount(2)
        self.meds_edit_tableWidget.setRowCount(0)
        self.meds_edit_tableWidget.setHorizontalHeaderLabels(['藥材名稱', '用量 (g)'])
        self.meds_edit_tableWidget.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.gridLayout.addWidget(self.meds_edit_tableWidget, 11, 0, 1, 4)

        # 湯藥名稱
        self.meds_edit_lineEdit_name = QtWidgets.QLineEdit(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.meds_edit_lineEdit_name.setFont(font)
        self.meds_edit_lineEdit_name.setObjectName("meds_edit_lineEdit_name")
        self.gridLayout.addWidget(self.meds_edit_lineEdit_name, 2, 0, 1, 4)

        self.label_2 = QtWidgets.QLabel(self)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.label_2.setFont(font)
        self.label_2.setObjectName("label_2")
        self.label_2.setText("庫存 (包)")
        self.gridLayout.addWidget(self.label_2, 3, 0, 1, 4)
        self.label_4 = QtWidgets.QLabel(self)
        self.label_4.setObjectName("label_4")
        self.label_4.setText("成份")
        self.gridLayout.addWidget(self.label_4, 9, 1, 1, 1)

        spacerItem = QtWidgets.QSpacerItem(700, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.gridLayout.addItem(spacerItem, 9, 2, 1, 1)

        cursor.execute('SELECT * FROM meds WHERE name = ?', (self.original_name,))
        conn.commit()
        result = cursor.fetchone()
        self.meds_id = result[0]
        self.original_meds_stock = result[2]
        self.original_meds_price = result[4]
        self.meds_edit_lineEdit_name.setText(self.original_name)
        self.meds_edit_spinBox_stock.setValue(self.original_meds_stock)
        if self.original_meds_price is not None:
            self.meds_edit_lineEdit_price.setText(str(self.original_meds_price))
        cursor.execute('SELECT h.name, mi.amount_g '
                       'FROM meds_ingredient AS mi, herbs AS h '
                       'WHERE h.id = mi.herbs_id AND mi.meds_id = ?', (self.meds_id, ))
        conn.commit()
        result = cursor.fetchall()
        for row in result:
            row_position = self.meds_edit_tableWidget.rowCount()
            self.meds_edit_tableWidget.insertRow(row_position)
            item_name = QtWidgets.QTableWidgetItem(row[0])
            item_name.setFlags(QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsEnabled)
            self.meds_edit_tableWidget.setItem(row_position, 0, item_name)
            item_amount = QtWidgets.QTableWidgetItem(str(row[1]))
            self.meds_edit_tableWidget.setItem(row_position, 1, item_amount)

        self.meds_edit_buttonBox.accepted.connect(self.accept)
        self.meds_edit_buttonBox.rejected.connect(self.reject)

    def insert_pushButton(self):
        select_herbs = Ui_Meds_Select_Herbs_Dialog()
        if select_herbs.exec() == QtWidgets.QDialog.Accepted:
            selected_herbs_name = select_herbs.herbs_name
            row_position = self.meds_edit_tableWidget.rowCount()
            # 檢查是否重複
            if row_position > 0:
                for row in range(row_position):
                    herbs_name = self.meds_edit_tableWidget.item(row, 0).text()
                    if selected_herbs_name == herbs_name:
                        error_message = QtWidgets.QMessageBox()
                        error_message.setIcon(QtWidgets.QMessageBox.Critical)
                        error_message.setText("藥材重複！")
                        error_message.setWindowTitle("錯誤")
                        error_message.exec()
                        return
            self.meds_edit_tableWidget.insertRow(row_position)
            item_name = QtWidgets.QTableWidgetItem(selected_herbs_name)
            item_name.setFlags(QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsEnabled)
            self.meds_edit_tableWidget.setItem(row_position, 0, item_name)
            item_amount = QtWidgets.QTableWidgetItem('0')
            self.meds_edit_tableWidget.setItem(row_position, 1, item_amount)

    def delete_pushButton(self):
        index = self.meds_edit_tableWidget.currentRow()
        self.meds_edit_tableWidget.removeRow(index)

    def accept(self):
        meds_name = self.meds_edit_lineEdit_name.text()
        meds_stock = self.meds_edit_spinBox_stock.text()
        meds_price = self.meds_edit_lineEdit_price.text()
        meds_name_changed = False
        meds_stock_changed = False
        meds_price_changed = False
        error_message = QtWidgets.QMessageBox()
        error_message.setIcon(QtWidgets.QMessageBox.Critical)
        error_message.setText("請輸入湯藥名稱！")
        error_message.setWindowTitle("錯誤")
        if meds_name is '':
            error_message.exec()
            return
        # 檢查是否重複
        if meds_name != self.original_name:
            cursor.execute('SELECT * FROM meds WHERE name = ?', (meds_name,))
            conn.commit()
            if len(cursor.fetchall()) != 0:
                error_message.setText("湯藥重複！")
                error_message.exec()
                return
            meds_name_changed = True
        meds_stock = int(meds_stock)
        # 檢查售價是否是數字
        if meds_price == '':
            meds_price = None
        else:
            try:
                meds_price = int(meds_price)
            except ValueError:
                error_message.setText("請輸入數字！")
                error_message.exec()
                return
        # 檢查成份用量是否是數字
        row_count = self.meds_edit_tableWidget.rowCount()
        check_for_delete = []
        for row in range(row_count):
            herbs_name = self.meds_edit_tableWidget.item(row, 0).text()
            check_for_delete.append(herbs_name)
            herbs_amount = self.meds_edit_tableWidget.item(row, 1).text()
            try:
                herbs_amount = float(herbs_amount)
            except ValueError:
                error_message = QtWidgets.QMessageBox()
                error_message.setIcon(QtWidgets.QMessageBox.Critical)
                error_message.setText("成份用量請輸入數字！")
                error_message.setWindowTitle("錯誤")
                error_message.exec()
                return
        # 開始更新資料庫
        QApplication.setOverrideCursor(QtCore.Qt.WaitCursor)
        if meds_stock != self.original_meds_stock:
            meds_stock_changed = True
        if meds_price != self.original_meds_price:
            meds_price_changed = True
        if (meds_name_changed is True) or (meds_price_changed is True) or (meds_stock_changed is True):
            cursor.execute('UPDATE meds SET name = ?, stock_pack = ?, price_pack = ? WHERE id = ?',
                           (meds_name, meds_stock, meds_price, self.meds_id))
            conn.commit()
        cursor.execute('SELECT mi.id, h.name FROM meds_ingredient AS mi, herbs AS h '
                       'WHERE h.id = mi.herbs_id AND mi.meds_id = ?', (self.meds_id, ))
        conn.commit()
        result = cursor.fetchall()
        for row in result:
            if row[1] not in check_for_delete:
                cursor.execute('DELETE FROM meds_ingredient '
                               'WHERE id = ?', (row[0],))
                conn.commit()
        meds_cost_pack = 0
        for row in range(row_count):
            herbs_name = self.meds_edit_tableWidget.item(row, 0).text()
            herbs_amount = self.meds_edit_tableWidget.item(row, 1).text()
            herbs_amount_g = float(herbs_amount)
            herbs_amount_money = round(herbs_amount_g / 3.75, 4)
            cursor.execute('SELECT h.id, mi.amount_g FROM meds_ingredient AS mi, herbs AS h '
                           'WHERE h.id = mi.herbs_id AND mi.meds_id = ? AND h.name = ?'
                           , (self.meds_id, herbs_name))
            conn.commit()
            result = cursor.fetchall()
            if len(result) != 0:
                herbs_id = result[0][0]
                if herbs_amount_g != result[0][1]:
                    cursor.execute('UPDATE meds_ingredient SET amount_g = ?, amount_money = ? '
                                   'WHERE meds_id = ? AND herbs_id = ?'
                                   , (herbs_amount_g, herbs_amount_money, self.meds_id, herbs_id))
                    conn.commit()
                cursor.execute('SELECT cost_per_catty FROM herbs WHERE name = ?', (herbs_name,))
                conn.commit()
                result = cursor.fetchone()
                herbs_cost_per_catty = float(result[0])
                meds_cost_pack += round((herbs_cost_per_catty / 600) * herbs_amount_g, 4)
            else:
                cursor.execute('SELECT id, cost_per_catty FROM herbs WHERE name = ?', (herbs_name, ))
                conn.commit()
                result = cursor.fetchone()
                herbs_id = result[0]
                herbs_cost_per_catty = float(result[1])
                meds_cost_pack += round((herbs_cost_per_catty / 600) * herbs_amount_g, 4)
                cursor.execute('INSERT OR IGNORE INTO meds_ingredient (meds_id, herbs_id, amount_g, amount_money) '
                               'VALUES (?, ?, ?, ?)', (self.meds_id, herbs_id, herbs_amount_g, herbs_amount_money))
                conn.commit()
        meds_cost_pack = round(meds_cost_pack, 4)
        cursor.execute('UPDATE meds SET cost_pack = ? WHERE id = ?', (meds_cost_pack, self.meds_id))
        conn.commit()
        QApplication.setOverrideCursor(QtCore.Qt.ArrowCursor)
        super(Ui_Meds_EditDialog, self).accept()


class Ui_Meds_CookDialog(QtWidgets.QDialog):

    def __init__(self, meds_name):
        super(Ui_Meds_CookDialog, self).__init__()
        self.meds_name = meds_name

        self.setObjectName("Meds_CookDialog")
        self.setWindowTitle("煎煮")
        self.resize(225, 130)
        font = QtGui.QFont()
        font.setPointSize(15)
        self.setFont(font)
        self.gridLayout = QtWidgets.QGridLayout(self)
        self.gridLayout.setObjectName("gridLayout")

        self.meds_cook_buttonBox = QtWidgets.QDialogButtonBox(self)
        self.meds_cook_buttonBox.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.meds_cook_buttonBox.setOrientation(QtCore.Qt.Horizontal)
        self.meds_cook_buttonBox.setStandardButtons(QtWidgets.QDialogButtonBox.Cancel|QtWidgets.QDialogButtonBox.Ok)
        self.meds_cook_buttonBox.setCenterButtons(True)
        self.meds_cook_buttonBox.setObjectName("meds_cook_buttonBox")
        self.gridLayout.addWidget(self.meds_cook_buttonBox, 6, 0, 1, 4)

        self.meds_cook_spinBox = QtWidgets.QSpinBox(self)
        self.meds_cook_spinBox.setObjectName("meds_cook_spinBox")
        self.meds_cook_spinBox.setValue(30)
        self.gridLayout.addWidget(self.meds_cook_spinBox, 3, 0, 1, 4)

        self.label = QtWidgets.QLabel(self)
        self.label.setObjectName("label")
        self.label.setText("數量 (包)")
        self.gridLayout.addWidget(self.label, 0, 0, 1, 4)

        self.meds_cook_buttonBox.accepted.connect(self.accept)
        self.meds_cook_buttonBox.rejected.connect(self.reject)

    def accept(self):
        pack = self.meds_cook_spinBox.text()
        cursor.execute('SELECT mi.herbs_id, h.name, h.stock_g, mi.amount_g \
            FROM meds AS m, meds_ingredient AS mi, herbs AS h \
            WHERE mi.meds_id = m.id AND mi.herbs_id = h.id AND m.name = ?', (self.meds_name, ))
        conn.commit()
        result = cursor.fetchall()
        stock_check = False
        stock_check_text = ''
        # 檢查庫存是否足夠
        for row in result:
            herb_name = row[1]
            herb_stock = row[2]
            herb_use_amount = row[3]
            herb_use_amount = herb_use_amount * float(pack)
            if herb_stock < herb_use_amount:
                stock_check = True
                stock_check_text += (herb_name + ' 庫存不足' + str(herb_use_amount - herb_stock) + 'g\n')
        if stock_check is True:
            error_message = QtWidgets.QMessageBox()
            error_message.setIcon(QtWidgets.QMessageBox.Critical)
            error_message.setText(stock_check_text)
            error_message.setWindowTitle("藥材庫存不足")
            error_message.exec()
            return
        else:
            for row in result:
                herb_name = row[1]
                herb_stock = row[2]
                herb_use_amount = row[3]
                herb_use_amount = herb_use_amount * float(pack)
                herb_edited_stock = herb_stock - herb_use_amount
                cursor.execute('UPDATE herbs SET stock_g = ? WHERE name = ?', (herb_edited_stock, herb_name))
                conn.commit()
            cursor.execute('UPDATE meds SET stock_pack = stock_pack + ? WHERE name = ?', (pack, self.meds_name))
            conn.commit()
            # Select 湯藥id
            cursor.execute('SELECT id FROM meds WHERE name = ?', (self.meds_name,))
            conn.commit()
            med_id = cursor.fetchone()[0]
            # 輸入歷史紀錄
            current_datetime = datetime.now()
            cursor.execute('INSERT OR IGNORE INTO history (action_name, meds_id, meds_name, number_pack, datetime)'
                           'VALUES (?, ?, ?, ?, ?)', ('煎煮', med_id, self.meds_name, pack, current_datetime))
            conn.commit()
            super(Ui_Meds_CookDialog, self).accept()


class Ui_History(QtWidgets.QMainWindow):

    def __init__(self):
        super(Ui_History, self).__init__()
        self.setupUi(self)

    def setupUi(self, MainWindow):
        MainWindow.setObjectName("Ui_History")
        MainWindow.resize(800, 600)
        font = QtGui.QFont()
        font.setPointSize(15)
        MainWindow.setFont(font)
        MainWindow.setWindowTitle("歷史紀錄")
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout = QtWidgets.QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName("gridLayout")

        # 歷史紀錄表格
        self.groupBox = QtWidgets.QGroupBox(self.centralwidget)
        self.groupBox.setMinimumSize(QtCore.QSize(589, 300))
        self.groupBox.setTitle("歷史紀錄")
        self.groupBox.setObjectName("groupBox")
        self.history_tableWidget = QtWidgets.QTableWidget(self.groupBox)
        self.history_tableWidget.setGeometry(QtCore.QRect(10, 30, 571, 261))
        self.history_tableWidget.setObjectName("history_tableWidget")
        self.history_tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.history_tableWidget_load()
        self.history_tableWidget.horizontalHeader().setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeToContents)
        self.history_tableWidget.horizontalHeader().setSectionResizeMode(1, QtWidgets.QHeaderView.ResizeToContents)
        self.history_tableWidget.horizontalHeader().setSectionResizeMode(2, QtWidgets.QHeaderView.Stretch)
        self.history_tableWidget.itemSelectionChanged.connect(self.row_selected_changed)
        self.gridLayout.addWidget(self.groupBox, 0, 0, 1, 1)

        # 詳細內容表格
        self.detail_groupBox = QtWidgets.QGroupBox(self.centralwidget)
        self.detail_groupBox.setTitle("詳細內容")
        self.detail_groupBox.setObjectName("groupBox_2")
        self.history_detail_tableWidget = QtWidgets.QTableWidget(self.detail_groupBox)
        self.history_detail_tableWidget.setGeometry(QtCore.QRect(10, 30, 571, 191))
        self.history_detail_tableWidget.setObjectName("history_detail_tableWidget")
        self.history_tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.history_detail_tableWidget.setColumnCount(3)
        self.history_detail_tableWidget.setRowCount(1)
        self.history_detail_tableWidget.setHorizontalHeaderLabels(['湯藥編號', '湯藥名稱', '數量 (包)'])
        self.history_detail_tableWidget.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.gridLayout.addWidget(self.detail_groupBox, 1, 0, 1, 1)
        self.history_detail_tableWidget.itemClicked.connect(self.handleItemClicked)

        self.verticalLayout = QtWidgets.QVBoxLayout()
        self.verticalLayout.setSizeConstraint(QtWidgets.QLayout.SetDefaultConstraint)
        self.verticalLayout.setSpacing(10)
        self.verticalLayout.setObjectName("verticalLayout")

        # 還原動作按鈕
        self.history_b_cancel_action = QtWidgets.QPushButton(self.centralwidget)
        self.history_b_cancel_action.setText("還原動作")
        self.history_b_cancel_action.setObjectName("history_b_cancel_action")
        self.history_b_cancel_action.clicked.connect(self.cancel)
        self.verticalLayout.addWidget(self.history_b_cancel_action)

        # 確認刪除紀錄
        self.history_b_delete_action = QtWidgets.QPushButton(self.centralwidget)
        self.history_b_delete_action.setText("刪除紀錄")
        self.history_b_delete_action.setObjectName("history_b_delete_action")
        self.history_b_delete_action.clicked.connect(self.delete_action)
        self.verticalLayout.addWidget(self.history_b_delete_action)

        # 關閉按鈕
        self.history_b_exit = QtWidgets.QPushButton(self.centralwidget)
        self.history_b_exit.setMinimumSize(QtCore.QSize(180, 0))
        self.history_b_exit.setText("關閉")
        self.history_b_exit.setObjectName("history_b_exit")
        self.history_b_exit.clicked.connect(self.close)
        self.verticalLayout.addWidget(self.history_b_exit)

        self.gridLayout.addLayout(self.verticalLayout, 0, 1, 2, 1)
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

    # 讀取歷史紀錄表格
    def history_tableWidget_load(self):
        self.history_tableWidget.setColumnCount(3)
        self.history_tableWidget.setRowCount(0)
        self.history_tableWidget.setHorizontalHeaderLabels(['紀錄編號', '動作名稱', '動作時間'])
        # 從資料庫書輸入藥材資料
        cursor.execute('SELECT id, action_name, datetime FROM history')
        conn.commit()
        result = cursor.fetchall()
        for row_number, row_data in enumerate(result):
            self.history_tableWidget.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                if column_number == 2:
                    data = datetime.strptime(data, '%Y-%m-%d %H:%M:%S.%f')
                    data = datetime.strftime(data, '%Y-%m-%d (%a) %H:%M:%S')
                item = QtWidgets.QTableWidgetItem(str(data))
                item.setTextAlignment(QtCore.Qt.AlignCenter)
                item.setFlags(QtCore.Qt.ItemIsSelectable | QtCore.Qt.ItemIsEnabled)
                self.history_tableWidget.setItem(row_number, column_number, item)

    # 選取歷史紀錄 - 顯示詳細內容
    def row_selected_changed(self):
        try:
            selected_row_id = int(self.history_tableWidget.selectedItems()[0].text())
            selected_row_action_name_text = self.history_tableWidget.selectedItems()[1].text()
            if selected_row_action_name_text == '售出' or selected_row_action_name_text == '煎煮':
                self.history_detail_tableWidget.setColumnCount(3)
                self.history_detail_tableWidget.setRowCount(0)
                self.history_detail_tableWidget.setHorizontalHeaderLabels(['湯藥編號', '湯藥名稱', '數量 (包)'])
                # 從資料庫書輸入藥材資料
                cursor.execute('SELECT meds_id, meds_name, number_pack \
                    FROM history WHERE id = ?', (selected_row_id, ))
                conn.commit()
                result = cursor.fetchone()
                self.history_detail_tableWidget.insertRow(0)
                for column, data in enumerate(result):
                    item = QtWidgets.QTableWidgetItem(str(data))
                    item.setFlags(QtCore.Qt.ItemIsEnabled)
                    self.history_detail_tableWidget.setItem(0, column, item)
            elif selected_row_action_name_text == '進貨':
                self.history_detail_tableWidget.setColumnCount(4)
                self.history_detail_tableWidget.setRowCount(0)
                self.history_detail_tableWidget.setHorizontalHeaderLabels(['藥材編號', '藥材名稱', '數量 (斤)', '確認收貨'])
                self.history_detail_tableWidget.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
                self.history_detail_tableWidget.horizontalHeader().setSectionResizeMode(3, QtWidgets.QHeaderView.ResizeToContents)
                cursor.execute('SELECT herbs_id, herbs_name, amount_catty, check_get \
                    FROM history_detail WHERE history_id = ? ORDER BY herbs_id', (selected_row_id, ))
                conn.commit()
                result = cursor.fetchall()
                for row_number, row_data in enumerate(result):
                    if row_number == 0:
                        self.history_detail_tableWidget.insertRow(row_number)
                        for col in range(4):
                            if col == 3:
                                item = QtWidgets.QTableWidgetItem('全選')
                                item.setFlags(QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
                                item.setCheckState(QtCore.Qt.Unchecked)
                                self.history_detail_tableWidget.setItem(row_number, col, item)
                            else:
                                item = QtWidgets.QTableWidgetItem()
                                item.setFlags(QtCore.Qt.NoItemFlags)
                                self.history_detail_tableWidget.setItem(row_number, col, item)
                    self.history_detail_tableWidget.insertRow(row_number+1)
                    for column_number, data in enumerate(row_data):
                        if column_number != 3:
                            item = QtWidgets.QTableWidgetItem(str(data))
                            item.setFlags(QtCore.Qt.ItemIsEnabled)
                        else:
                            item = QtWidgets.QTableWidgetItem()
                            item.setFlags(QtCore.Qt.ItemIsUserCheckable | QtCore.Qt.ItemIsEnabled)
                            if data == 'False':
                                item.setCheckState(QtCore.Qt.Unchecked)
                            else:
                                item.setCheckState(QtCore.Qt.Checked)
                        self.history_detail_tableWidget.setItem(row_number+1, column_number, item)
        except IndexError:
            return

    def handleItemClicked(self, item):
        try:
            if item.column() == 3:
                if item.row() == 0:
                    if item.checkState() == QtCore.Qt.Checked:
                        for table_row in range(self.history_detail_tableWidget.rowCount()):
                            self.history_detail_tableWidget.item(table_row, 3).setCheckState(QtCore.Qt.Checked)
                            self.check_sql_state(table_row)
                    else:
                        for table_row in range(self.history_detail_tableWidget.rowCount()):
                            self.history_detail_tableWidget.item(table_row, 3).setCheckState(QtCore.Qt.Unchecked)
                            self.check_sql_state(table_row)
                else:
                    self.check_sql_state(item.row())
        except Exception:
            print(traceback.format_exc())

    def check_sql_state(self, row):
        QApplication.setOverrideCursor(QtCore.Qt.WaitCursor)
        if row > 0:
            history_id = int(self.history_tableWidget.selectedItems()[0].text())
            herbs_id = int(self.history_detail_tableWidget.item(row, 0).text())
            history_amount_g = float(self.history_detail_tableWidget.item(row, 2).text()) * 600
            if self.history_detail_tableWidget.item(row, 3).checkState() == QtCore.Qt.Checked:
                new_check = 'True'
            else:
                new_check = 'False'
            cursor.execute('SELECT check_get FROM history_detail \
                WHERE history_id = ? AND herbs_id = ?', (history_id, herbs_id))
            conn.commit()
            result = cursor.fetchone()[0]
            if result != new_check:
                if new_check == 'False':
                    cursor.execute('UPDATE history_detail SET check_get = ? \
                        WHERE history_id = ? AND herbs_id = ?', ('False', history_id, herbs_id))
                    conn.commit()
                    cursor.execute('UPDATE herbs SET stock_g = stock_g - ? \
                            WHERE id = ?', (history_amount_g, herbs_id))
                    conn.commit()
                else:
                    cursor.execute('UPDATE history_detail SET check_get = ? \
                        WHERE history_id = ? AND herbs_id = ?', ('True', history_id, herbs_id))
                    conn.commit()
                    cursor.execute('UPDATE herbs SET stock_g = stock_g + ? \
                            WHERE id = ?', (history_amount_g, herbs_id))
                    conn.commit()
            QApplication.setOverrideCursor(QtCore.Qt.ArrowCursor)
            return

    # 還原動作
    def cancel(self):
        try:
            selected_row_id = int(self.history_tableWidget.selectedItems()[0].text())
            selected_row_action_name_text = self.history_tableWidget.selectedItems()[1].text()
            # 檢查是否有被刪除的
            error_message = QtWidgets.QMessageBox()
            error_message.setIcon(QtWidgets.QMessageBox.Critical)
            error_message.setText("湯藥已被刪除\n無法還原動作！")
            error_message.setWindowTitle("錯誤")
            if selected_row_action_name_text == '售出' or selected_row_action_name_text == '煎煮':
                meds_id = self.history_detail_tableWidget.item(0, 0).text()
                cursor.execute('SELECT * FROM meds WHERE id = ?', (meds_id, ))
                conn.commit()
                if len(cursor.fetchall()) == 0:
                    error_message.exec()
                    return
            elif selected_row_action_name_text == '進貨':
                error_text = ''
                for row in range(self.history_detail_tableWidget.rowCount()):
                    if row > 0:
                        herbs_id = int(self.history_detail_tableWidget.item(row, 0).text())
                        herbs_name = self.history_detail_tableWidget.item(row, 1).text()
                        cursor.execute('SELECT * FROM herbs WHERE id = ?', (herbs_id,))
                        conn.commit()
                        if len(cursor.fetchall()) == 0:
                            error_text += (herbs_name + ' 已被刪除\n')
                if error_text != '':
                    error_text += '無法還原動作！'
                    error_message.setText(error_text)
                    error_message.exec()
                    return

            selected_row_date_text = self.history_tableWidget.selectedItems()[2].text()
            check_text = '取消 ' + selected_row_action_name_text + '？\n\n' + selected_row_date_text
            cancel_check_message = QtWidgets.QMessageBox()
            cancel_check_message.setIcon(QtWidgets.QMessageBox.Question)
            cancel_check_message.setWindowTitle('還原動作')
            cancel_check_message.setText(check_text)
            cancel_check_message.setStandardButtons(QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.Cancel)
            cancel_check_message.setDefaultButton(QtWidgets.QMessageBox.Cancel)
            cancel_check_message.button(QtWidgets.QMessageBox.Yes).setText('確定')
            cancel_check_message.button(QtWidgets.QMessageBox.Cancel).setText('取消')
            reply = cancel_check_message.exec()
            if reply == QtWidgets.QMessageBox.Yes:
                if selected_row_action_name_text == '售出':
                    cursor.execute('SELECT h.meds_id, h.number_pack, m.stock_pack \
                        FROM history AS h, meds AS m \
                        WHERE m.id = h.meds_id AND h.id = ?', (selected_row_id,))
                    conn.commit()
                    result = cursor.fetchone()
                    med_id = result[0]
                    new_pack = result[2] + result[1]
                    cursor.execute('UPDATE meds SET stock_pack = ? WHERE id = ?', (new_pack, med_id))
                    conn.commit()
                    cursor.execute('DELETE FROM history WHERE id = ?', (selected_row_id, ))
                    conn.commit()
                    self.history_tableWidget_load()
                    self.history_detail_tableWidget.setRowCount(0)
                    self.history_detail_tableWidget.insertRow(0)
                elif selected_row_action_name_text == '煎煮':
                    med_name = self.history_detail_tableWidget.item(0, 1).text()
                    cook_pack = int(self.history_detail_tableWidget.item(0, 2).text())
                    cursor.execute('SELECT mi.herbs_id, h.name, h.stock_g, mi.amount_g \
                        FROM meds AS m, meds_ingredient AS mi, herbs AS h \
                        WHERE mi.meds_id = m.id AND mi.herbs_id = h.id AND m.name = ?', (med_name,))
                    conn.commit()
                    result = cursor.fetchall()
                    for row in result:
                        herb_name = row[1]
                        herb_stock = row[2]
                        herb_use_amount = row[3] * float(cook_pack)
                        herb_edited_stock = herb_stock + herb_use_amount
                        cursor.execute('UPDATE herbs SET stock_g = ? WHERE name = ?', (herb_edited_stock, herb_name))
                        conn.commit()
                    cursor.execute('UPDATE meds SET stock_pack = stock_pack + ? WHERE name = ?'
                                   , (cook_pack, med_name))
                    conn.commit()
                    cursor.execute('DELETE FROM history WHERE id = ?', (selected_row_id,))
                    conn.commit()
                    self.history_tableWidget_load()
                    self.history_detail_tableWidget.setRowCount(0)
                    self.history_detail_tableWidget.insertRow(0)
                elif selected_row_action_name_text == '進貨':
                    cursor.execute('SELECT hd.herbs_id, h.stock_g, hd.amount_catty, hd.check_get \
                        FROM history_detail AS hd, herbs AS h \
                        WHERE h.id = hd.herbs_id AND hd.history_id = ?', (selected_row_id, ))
                    conn.commit()
                    result = cursor.fetchall()
                    for row in result:
                        herb_id = row[0]
                        new_stock_g = row[1] - (row[2] * 600)
                        check_get = row[3]
                        if check_get != 'False':
                            cursor.execute('UPDATE herbs SET stock_g = ? WHERE id = ?', (new_stock_g, herb_id))
                            conn.commit()
                    cursor.execute('DELETE FROM history_detail WHERE history_id = ?', (selected_row_id,))
                    conn.commit()
                    cursor.execute('DELETE FROM history WHERE id = ?', (selected_row_id,))
                    conn.commit()
                    self.history_tableWidget_load()
                    self.history_detail_tableWidget.setRowCount(0)
                    self.history_detail_tableWidget.insertRow(0)
        except IndexError:
            return
        # except Exception:
        #     print(traceback.format_exc())

    # 刪除紀錄
    def delete_action(self):
        try:
            selected_row_id = int(self.history_tableWidget.selectedItems()[0].text())
            selected_row_action_name_text = self.history_tableWidget.selectedItems()[1].text()
            selected_row_date_text = self.history_tableWidget.selectedItems()[2].text()
            check_text = '刪除 ' + selected_row_action_name_text + '？\n(動作將不會還原)\n\n' + selected_row_date_text
            cancel_check_message = QtWidgets.QMessageBox()
            cancel_check_message.setIcon(QtWidgets.QMessageBox.Question)
            cancel_check_message.setWindowTitle('還原動作')
            cancel_check_message.setText(check_text)
            cancel_check_message.setStandardButtons(QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.Cancel)
            cancel_check_message.setDefaultButton(QtWidgets.QMessageBox.Cancel)
            cancel_check_message.button(QtWidgets.QMessageBox.Yes).setText('確定')
            cancel_check_message.button(QtWidgets.QMessageBox.Cancel).setText('取消')
            reply = cancel_check_message.exec()
            if reply == QtWidgets.QMessageBox.Yes:
                if selected_row_action_name_text == '售出' or selected_row_action_name_text == '煎煮':
                    cursor.execute('DELETE FROM history WHERE id = ?', (selected_row_id,))
                    conn.commit()
                elif selected_row_action_name_text == '進貨':
                    cursor.execute('DELETE FROM history_detail WHERE history_id = ?', (selected_row_id,))
                    conn.commit()
                    cursor.execute('DELETE FROM history WHERE id = ?', (selected_row_id,))
                    conn.commit()
                self.history_tableWidget_load()
                self.history_detail_tableWidget.setRowCount(0)
                self.history_detail_tableWidget.insertRow(0)
        except IndexError:
            return


if __name__ == "__main__":
    import sys

    app = QApplication(sys.argv)

    ui_main = Ui_MainWindow()
    ui_main.show()

    sys.exit(app.exec_())
