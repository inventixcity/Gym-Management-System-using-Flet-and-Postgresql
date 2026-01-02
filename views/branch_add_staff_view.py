import flet as ft
from models.staff_model import StaffModel

class BranchAddStaffView(ft.View):
    def __init__(self, page: ft.Page, app_controller):
        super().__init__(route="/branch/add_staff")
        self.page = page
        self.app_controller = app_controller
        self.staff_model = StaffModel()
        self.bgcolor = ft.Colors.GREY_100
        self.padding = 20
        
        self.branch_id = self.app_controller.current_user['branch_id']

        # Form Fields
        self.name_field = ft.TextField(label="Full Name", border_radius=10, prefix_icon=ft.Icons.PERSON)
        self.role_field = ft.Dropdown(
            label="Role", 
            border_radius=10, 
            prefix_icon=ft.Icons.WORK,
            options=[
                ft.dropdown.Option("Trainer"),
                ft.dropdown.Option("Receptionist"),
                ft.dropdown.Option("Cleaner"),
                ft.dropdown.Option("Manager")
            ]
        )
        self.phone_field = ft.TextField(label="Phone Number", border_radius=10, prefix_icon=ft.Icons.PHONE)
        self.email_field = ft.TextField(label="Email Address", border_radius=10, prefix_icon=ft.Icons.EMAIL)
        self.salary_field = ft.TextField(label="Salary", border_radius=10, prefix_icon=ft.Icons.ATTACH_MONEY, keyboard_type=ft.KeyboardType.NUMBER)
        
        # Date Picker for Hire Date
        self.hire_date_field = ft.TextField(label="Hire Date (YYYY-MM-DD)", value="2023-01-01", border_radius=10, prefix_icon=ft.Icons.CALENDAR_TODAY, read_only=True)
        
        def on_date_change(e):
            self.hire_date_field.value = e.control.value.strftime('%Y-%m-%d')
            self.hire_date_field.update()

        self.date_picker = ft.DatePicker(
            on_change=on_date_change,
        )
        # self.page.overlay.append(self.date_picker) # Don't append to overlay in init if not needed, or handle carefully
        
        self.hire_date_field.on_click = lambda _: self.page.open(self.date_picker)

        self.controls = [
            ft.Row([
                ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: self.page.go("/branch_dashboard")),
                ft.Text("Add New Staff", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
            ]),
            ft.Divider(),
            ft.Container(
                content=ft.Column([
                    ft.Text("Staff Details", size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_700),
                    ft.Container(height=10),
                    self.name_field,
                    ft.Row([
                        ft.Container(self.role_field, expand=True),
                        ft.Container(self.salary_field, expand=True),
                    ], spacing=20),
                    ft.Row([
                        ft.Container(self.phone_field, expand=True),
                        ft.Container(self.email_field, expand=True),
                    ], spacing=20),
                    self.hire_date_field,
                    ft.Container(height=20),
                    ft.ElevatedButton(
                        "Save Staff Member", 
                        icon=ft.Icons.SAVE, 
                        style=ft.ButtonStyle(
                            bgcolor=ft.Colors.BLUE_600, 
                            color=ft.Colors.WHITE, 
                            padding=20,
                            shape=ft.RoundedRectangleBorder(radius=10)
                        ),
                        width=400,
                        on_click=self._save_staff
                    )
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                bgcolor=ft.Colors.WHITE,
                padding=40,
                border_radius=20,
                shadow=ft.BoxShadow(blur_radius=15, color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK)),
                width=600,
                alignment=ft.alignment.center
            )
        ]

    def _save_staff(self, e):
        try:
            if not all([self.name_field.value, self.role_field.value, self.phone_field.value, self.email_field.value, self.salary_field.value]):
                self.page.open(ft.SnackBar(ft.Text("Please fill in all fields"), bgcolor=ft.Colors.RED))
                return

            self.staff_model.create_staff(
                self.branch_id, 
                self.name_field.value, 
                self.role_field.value, 
                self.phone_field.value, 
                self.email_field.value, 
                float(self.salary_field.value), 
                self.hire_date_field.value
            )
            self.page.open(ft.SnackBar(ft.Text("Staff added successfully"), bgcolor=ft.Colors.GREEN))
            self.page.go("/branch_dashboard")
        except Exception as ex:
            error_msg = str(ex)
            if "unique constraint" in error_msg:
                error_msg = "Email or Phone already exists."
            self.page.open(ft.SnackBar(ft.Text(f"Error: {error_msg}"), bgcolor=ft.Colors.RED))
