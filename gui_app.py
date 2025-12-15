import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                             QHBoxLayout, QLabel, QSpinBox, QPushButton,
                             QTextEdit, QGroupBox, QMessageBox)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from random_selector import PositionSelector


class RandomSelectorGUI(QMainWindow):
    """随机选择器GUI主窗口"""

    def __init__(self):
        super().__init__()
        self.selector = PositionSelector()
        self.init_ui()

    def init_ui(self):
        """初始化用户界面"""
        self.setWindowTitle("位置随机抽取工具")
        self.setGeometry(100, 100, 600, 500)

        # 创建中心部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # 主布局
        main_layout = QVBoxLayout()

        # 标题
        title_label = QLabel("位置随机抽取系统")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(title_label)

        # 输入区域
        input_group = QGroupBox("抽取数量设置")
        input_layout = QVBoxLayout()

        # A位置输入
        a_layout = QHBoxLayout()
        a_layout.addWidget(QLabel("坦克位置 (1-13):"))
        self.spin_a = QSpinBox()
        self.spin_a.setRange(0, 1)
        self.spin_a.setValue(0)
        self.spin_a.setToolTip("可抽取0或1个数")
        a_layout.addWidget(self.spin_a)
        a_layout.addWidget(QLabel("个"))
        a_layout.addStretch()
        input_layout.addLayout(a_layout)

        # B位置输入
        b_layout = QHBoxLayout()
        b_layout.addWidget(QLabel("输出位置 (1-20):"))
        self.spin_b = QSpinBox()
        self.spin_b.setRange(0, 2)
        self.spin_b.setValue(0)
        self.spin_b.setToolTip("可抽取0, 1或2个数")
        b_layout.addWidget(self.spin_b)
        b_layout.addWidget(QLabel("个"))
        b_layout.addStretch()
        input_layout.addLayout(b_layout)

        # C位置输入
        c_layout = QHBoxLayout()
        c_layout.addWidget(QLabel("支援位置 (1-11):"))
        self.spin_c = QSpinBox()
        self.spin_c.setRange(0, 2)
        self.spin_c.setValue(0)
        self.spin_c.setToolTip("可抽取0, 1或2个数")
        c_layout.addWidget(self.spin_c)
        c_layout.addWidget(QLabel("个"))
        c_layout.addStretch()
        input_layout.addLayout(c_layout)

        input_group.setLayout(input_layout)
        main_layout.addWidget(input_group)

        # 按钮区域
        button_layout = QHBoxLayout()

        self.btn_select = QPushButton("开始抽取")
        self.btn_select.setStyleSheet(
            "QPushButton { background-color: #4CAF50; color: white; padding: 10px; font-size: 14px; }")
        self.btn_select.clicked.connect(self.perform_selection)
        button_layout.addWidget(self.btn_select)

        self.btn_clear = QPushButton("清空结果")
        self.btn_clear.setStyleSheet(
            "QPushButton { background-color: #f44336; color:  white; padding: 10px; font-size: 14px; }")
        self.btn_clear.clicked.connect(self.clear_results)
        button_layout.addWidget(self.btn_clear)

        main_layout.addLayout(button_layout)

        # 结果显示区域
        result_group = QGroupBox("抽取结果")
        result_layout = QVBoxLayout()

        self.result_text = QTextEdit()
        self.result_text.setReadOnly(True)
        self.result_text.setFont(QFont("Courier", 12))
        result_layout.addWidget(self.result_text)

        result_group.setLayout(result_layout)
        main_layout.addWidget(result_group)

        central_widget.setLayout(main_layout)

    def perform_selection(self):
        """执行随机抽取"""
        try:
            count_a = self.spin_a.value()
            count_b = self.spin_b.value()
            count_c = self.spin_c.value()

            # 检查是否所有数量都为0
            if count_a == 0 and count_b == 0 and count_c == 0:
                QMessageBox.warning(self, "提示", "请至少选择一个位置进行抽取！")
                return

            # 执行抽取
            result_a, result_b, result_c = self.selector.select(count_a, count_b, count_c)

            # 显示结果
            result_text = "=" * 40 + "\n"
            result_text += "抽取结果\n"
            result_text += "=" * 40 + "\n\n"
            result_text += f"坦克位置 (1-13):\n"
            result_text += f"  抽取 {count_a} 个 → {result_a if result_a else '无'}\n\n"
            result_text += f"输出位置 (1-20):\n"
            result_text += f"  抽取 {count_b} 个 → {result_b if result_b else '无'}\n\n"
            result_text += f"支援位置 (1-11):\n"
            result_text += f"  抽取 {count_c} 个 → {result_c if result_c else '无'}\n"
            result_text += "=" * 40 + "\n"

            self.result_text.append(result_text)

        except Exception as e:
            QMessageBox.critical(self, "错误", f"抽取失败：{str(e)}")

    def clear_results(self):
        """清空结果显示"""
        self.result_text.clear()


def main():
    app = QApplication(sys.argv)
    window = RandomSelectorGUI()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()