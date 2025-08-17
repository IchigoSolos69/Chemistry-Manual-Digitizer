import sys
import pandas as pd
from PyQt5.QtWidgets import QApplication, QMessageBox, QMainWindow, QVBoxLayout, QLabel, QPushButton, QLineEdit, QTextEdit, QWidget, QHBoxLayout, QGroupBox, QScrollArea, QTableWidget, QTableWidgetItem, QAbstractItemView
from PyQt5.QtGui import QFont
import pyttsx3
import json

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ChemCloud")
        self.setGeometry(100, 100, 800, 600)

        try:
            with open('D:\\Python_Projects\\chem_mini_project\\experiments.json', 'r', encoding='utf-8') as file:
                self.experiments = json.load(file)["experiments"]
            print("Experiment data loaded successfully.")
        except Exception as e:
            print(f"Error loading experiment data: {e}")
            self.experiments = {}

        self.setStyleSheet("background-color: #2E2E2E; color: white;")

        main_layout = QHBoxLayout()

        search_box = QVBoxLayout()
        search_group = QGroupBox("Search Experiments")
        search_group.setStyleSheet("background-color: #3E3E3E;")

        self.search_bar = QLineEdit(self)
        self.search_bar.setPlaceholderText("Search by Experiment Number or Title: ")
        search_box.addWidget(self.search_bar)

        self.search_button = QPushButton("Search", self)
        self.search_button.clicked.connect(self.search_experiment)
        search_box.addWidget(self.search_button)

        search_group.setLayout(search_box)
        main_layout.addWidget(search_group)

        exp_box_layout = QVBoxLayout()
        exp_group = QGroupBox("All Experiments")
        exp_group.setStyleSheet("background-color: #3E3E3E;")

        scroll_area = QScrollArea(self) 
        exp_list_widget = QWidget()
        exp_list_layout = QVBoxLayout()

        for exp_num, exp_data in self.experiments.items():
            if isinstance(exp_data, dict): 
                exp_button = QPushButton(f"Experiment {exp_data['experiment_number']}: {exp_data['title']}", self)
                exp_button.setStyleSheet("background-color: #5E5E5E; color: white;")
                exp_button.clicked.connect(lambda _, exp=exp_data: self.show_experiment(exp)) 
                exp_list_layout.addWidget(exp_button)

        exp_list_widget.setLayout(exp_list_layout)
        scroll_area.setWidgetResizable(True)
        scroll_area.setWidget(exp_list_widget)

        exp_box_layout.addWidget(scroll_area)
        exp_group.setLayout(exp_box_layout)
        main_layout.addWidget(exp_group)

        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)

    def show_error_message(self):
        error_msg = QMessageBox()
        error_msg.setIcon(QMessageBox.Critical)
        error_msg.setText("An error occurred!")
        error_msg.setInformativeText("Experiment data not found.")
        error_msg.setWindowTitle("Error")
        error_msg.setStandardButtons(QMessageBox.Ok)
        error_msg.exec_()

    def search_experiment(self):
        query = self.search_bar.text().strip().lower()
        print(f"Searching for: {query}")

        found_experiment = None
        for exp_num, exp_data in self.experiments.items():
            if query in exp_num.lower() or query in exp_data['title'].lower():
                found_experiment = exp_data
                print(f"Experiment found: {exp_data['title']}")
                break

        if found_experiment:
            self.exp_window = ExperimentWindow(found_experiment)
            self.exp_window.show()
        else:
            self.show_error_message()

    def show_experiment(self, experiment):
        print(f"Displaying: {experiment['title']}")
        self.exp_window = ExperimentWindow(experiment)
        self.exp_window.show()

class ExperimentWindow(QMainWindow):
    def __init__(self, experiment):
        super().__init__()
        self.setWindowTitle(f"Experiment {experiment['experiment_number']} Details")
        self.setGeometry(500,200,500,500)

        layout = QVBoxLayout()

        self.setStyleSheet("background-color: #2E2E2E; color: white;")

        self.title_label = QLabel(f"Title: {experiment['title']}")
        self.title_label.setStyleSheet("font-size: 10pt;")
        layout.addWidget(self.title_label)

        layout.addSpacing(25)

        self.prior_concept_label = QLabel(f"Prior Concept: {experiment['prior_concept']}")
        self.prior_concept_label.setStyleSheet("font-size: 10pt;")
        layout.addWidget(self.prior_concept_label)

        layout.addSpacing(25)

        self.new_concepts_label = QLabel(f"New Concepts: {experiment['new_concepts']}")
        self.new_concepts_label.setStyleSheet("font-size: 10pt;")
        layout.addWidget(self.new_concepts_label)

        layout.addSpacing(25)

        self.theory_label = QLabel("Theory:")
        self.theory_label.setFont(QFont("Play", 12, QFont.Bold))
        self.theory_text = QTextEdit()
        theory_content = "\n\n".join(experiment['theory'].values())
        self.theory_text.setText(theory_content)
        self.theory_text.setStyleSheet("font-size: 10pt;")
        self.theory_text.setMinimumSize(400, 111)
        self.theory_text.setReadOnly(True)
        layout.addWidget(self.theory_label)
        layout.addWidget(self.theory_text)

        self.read_theory_button = QPushButton("Read Theory")
        self.read_theory_button.clicked.connect(lambda: self.read_theory(experiment))
        layout.addWidget(self.read_theory_button)
        self.read_theory_button.setStyleSheet("background-color: #5E5E5E; color: white;")

        layout.addSpacing(25)

        self.concept_structure_label = QLabel("Concept Structures:")
        self.concept_structure_label.setFont(QFont("Play", 12, QFont.Bold))
        self.concept_structure_text = QTextEdit()
        concept_structure_content = "\n\n".join(experiment['concept_structure'].values())
        self.concept_structure_text.setText(concept_structure_content)
        self.concept_structure_text.setStyleSheet("font-size: 10pt;")
        self.concept_structure_text.setMinimumSize(400, 111)
        self.concept_structure_text.setReadOnly(True)
        layout.addWidget(self.concept_structure_label)
        layout.addWidget(self.concept_structure_text)

        layout.addSpacing(25)

        self.information_input_label = QLabel("Information Input:")
        self.information_input_label.setFont(QFont("Play", 12, QFont.Bold))
        self.information_input_text = QTextEdit()
        information_input_content = "\n\n".join(experiment['information_input'].values())
        self.information_input_text.setText(information_input_content)
        self.information_input_text.setStyleSheet("font-size: 10pt;")
        self.information_input_text.setMinimumSize(400, 130)
        self.information_input_text.setReadOnly(True)
        layout.addWidget(self.information_input_label)
        layout.addWidget(self.information_input_text)

        if experiment['experiment_number'] == "Part A: 1B":
            self.part_a_2b_label = QLabel("Types of alkalinities present in the water sample.")
            self.part_a_2b_label.setFont(QFont("Play", 11))
            self.part_a_2b_label.setStyleSheet("color: white;")
            layout.addWidget(self.part_a_2b_label)

            data = {
                "Relation between V₁ and V₂": ["V₁ = 0", "V₁ = V₂", "V₁ = 1/2 V₂", "V₁ > 1/2 V₂", "V₁ < 1/2 V₂"],
                "Relation between P and M": ["P = 0", "P = M", "P = 1/2 M", "P > 1/2 M", "P < 1/2 M"],
                "Hydroxide (OH⁻) (in ppm)": ["-", "P", "-", "2P - M", "-"],
                "Carbonate (CO₃²⁻) (in ppm)": ["-", "-", "2P", "2(M - P)", "2P"],
                "Bicarbonate (HCO₃⁻) (in ppm)": ["M", "-", "-", "-", "M - 2P"]
            }

            df = pd.DataFrame(data)
            self.table_widget = QTableWidget()
            self.table_widget.setRowCount(df.shape[0])
            self.table_widget.setColumnCount(df.shape[1])
            self.table_widget.setHorizontalHeaderLabels(df.columns)

            for i in range(df.shape[0]):
                for j in range(df.shape[1]):
                    self.table_widget.setItem(i, j, QTableWidgetItem(str(df.iloc[i, j])))

            self.table_widget.setEditTriggers(QAbstractItemView.NoEditTriggers)

            self.table_widget.setStyleSheet(
                    """
                    QTableWidget {
                        background-color: #5E5E5E; 
                        color: white; 
                        font-size: 10pt;
                        selection-background-color: #3E3E3E; 
                        selection-color: white;
                    }
                    QHeaderView::section {
                        background-color: #3E3E3E; 
                        color: white; 
                        font-weight: bold; 
                        font-size: 10pt; 
                        border: 1px solid #5E5E5E;
                    }
                    """
                )

            self.table_widget.resizeColumnsToContents()
            self.table_widget.setMinimumSize(600, 200)

            layout.addWidget(self.table_widget)

        layout.addSpacing(25)

        self.intellectual_skills_label = QLabel("Intellectual Skills:")
        self.intellectual_skills_label.setFont(QFont("Play", 12, QFont.Bold))
        intellectual_skills_content = "\n\n".join(experiment.get('intellectual_skills', {}).values()) if experiment.get('intellectual_skills') else "No Intellectual Skills data available."
        self.intellectual_skills_text = QTextEdit()
        self.intellectual_skills_text.setText(intellectual_skills_content)
        self.intellectual_skills_text.setStyleSheet("font-size: 10pt;")
        self.intellectual_skills_text.setMinimumSize(400, 111)
        self.intellectual_skills_text.setReadOnly(True)
        layout.addWidget(self.intellectual_skills_label)
        layout.addWidget(self.intellectual_skills_text)

        layout.addSpacing(25)

        self.motor_skills_label = QLabel("Motor Skills:")
        self.motor_skills_label.setFont(QFont("Play", 12, QFont.Bold))
        motor_skills_content = "\n\n".join(experiment.get('motor_skills', {}).values()) if experiment.get('motor_skills') else "No Motor Skills data available."
        self.motor_skills_text = QTextEdit()
        self.motor_skills_text.setText(motor_skills_content)
        self.motor_skills_text.setStyleSheet("font-size: 10pt;")
        self.motor_skills_text.setMinimumSize(400, 111)
        self.motor_skills_text.setReadOnly(True)
        layout.addWidget(self.motor_skills_label)
        layout.addWidget(self.motor_skills_text)

        layout.addSpacing(25)

        self.chemicals_label = QLabel(f"Chemicals: {experiment['chemicals']}")
        self.chemicals_label.setStyleSheet("font-size: 10pt;")
        layout.addWidget(self.chemicals_label)

        layout.addSpacing(25)

        self.apparatus_label = QLabel(f"Apparatus: {experiment['apparatus']}")
        self.apparatus_label.setStyleSheet("font-size: 10pt;")
        layout.addWidget(self.apparatus_label)

        layout.addSpacing(25)

        self.procedure_label = QLabel("Stepwise Procedure:")
        self.procedure_label.setFont(QFont("Play", 12, QFont.Bold))
        self.procedure_text = QTextEdit()
        procedure_content = "\n\n".join(experiment['stepwise_procedure'].values())
        self.procedure_text.setText(procedure_content)
        self.procedure_text.setStyleSheet("font-size: 10pt;")
        self.procedure_text.setMinimumSize(400, 111)
        self.procedure_text.setReadOnly(True)
        layout.addWidget(self.procedure_label)
        layout.addWidget(self.procedure_text)
        
        self.read_procedure_button = QPushButton("Read Procedure")
        self.read_procedure_button.clicked.connect(lambda: self.read_procedure(experiment))
        layout.addWidget(self.read_procedure_button)
        self.read_procedure_button.setStyleSheet("background-color: #5E5E5E; color: white;")

        layout.addSpacing(25)

        self.calculations_label = QLabel("Calculations:")
        self.calculations_label.setFont(QFont("Play", 12, QFont.Bold))
        self.calculations_text = QTextEdit()
        calculations_content = "\n\n".join(experiment['calculations'].values())
        self.calculations_text.setText(calculations_content)
        self.calculations_text.setStyleSheet("font-size: 10pt;")
        self.calculations_text.setMinimumSize(400, 111)
        self.calculations_text.setReadOnly(True)
        layout.addWidget(self.calculations_label)
        layout.addWidget(self.calculations_text)

        layout.addSpacing(25)

        self.result_label = QLabel(f"Result: {experiment['result']}")
        self.result_label.setStyleSheet("font-size: 10pt;")
        layout.addWidget(self.result_label)

        scroll_area = QScrollArea(self)
        scroll_area.setWidgetResizable(True)

        container = QWidget()
        container.setLayout(layout)
        scroll_area.setWidget(container)

        self.setCentralWidget(scroll_area)

        self.engine = pyttsx3.init()

    def read_theory(self, experiment):
        voices = self.engine.getProperty('voices')
        self.engine.setProperty('voice', voices[1].id)  # Currently Set to female voice
        rate = self.engine.getProperty('rate')
        self.engine.setProperty('rate', rate-40) 

        theory_content = "\n\n".join(experiment['theory'].values())
        self.engine.say(theory_content)
        self.engine.runAndWait()

    def read_procedure(self, experiment):
        voices = self.engine.getProperty('voices')
        self.engine.setProperty('voice', voices[1].id)  # Currently Set to female voice
        rate = self.engine.getProperty('rate')
        self.engine.setProperty('rate', rate-40)

        procedure_content = "\n\n".join(experiment['stepwise_procedure'].values())
        self.engine.say(procedure_content)
        self.engine.runAndWait()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
