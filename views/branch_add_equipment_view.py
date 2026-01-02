import flet as ft
from models.equipment_model import EquipmentModel

class BranchAddEquipmentView(ft.View):
    def __init__(self, page: ft.Page, app_controller):
        super().__init__(route="/branch/add_equipment")
        self.page = page
        self.app_controller = app_controller
        self.equipment_model = EquipmentModel()
        self.bgcolor = ft.Colors.GREY_100
        self.padding = 20
        
        self.branch_id = self.app_controller.current_user['branch_id']

        # Form Fields
        self.name_field = ft.TextField(label="Equipment Name", border_radius=10, prefix_icon=ft.Icons.FITNESS_CENTER)
        self.manufacturer_field = ft.TextField(label="Manufacturer", border_radius=10, prefix_icon=ft.Icons.BUSINESS)
        self.model_field = ft.TextField(label="Model Number", border_radius=10, prefix_icon=ft.Icons.NUMBERS)
        self.condition_field = ft.Dropdown(
            label="Condition", 
            border_radius=10, 
            prefix_icon=ft.Icons.CHECK_CIRCLE,
            options=[
                ft.dropdown.Option("New"),
                ft.dropdown.Option("Good"),
                ft.dropdown.Option("Fair"),
                ft.dropdown.Option("Poor")
            ]
        )
        
        # Date Pickers
        self.purchase_date_field = ft.TextField(label="Purchase Date", value="2023-01-01", border_radius=10, prefix_icon=ft.Icons.CALENDAR_TODAY, read_only=True)
        self.warranty_field = ft.TextField(label="Warranty Expiry", value="2025-01-01", border_radius=10, prefix_icon=ft.Icons.SECURITY, read_only=True)
        self.service_field = ft.TextField(label="Last Service Date", value="2023-01-01", border_radius=10, prefix_icon=ft.Icons.BUILD, read_only=True)

        def on_purchase_date_change(e):
            self.purchase_date_field.value = e.control.value.strftime('%Y-%m-%d')
            self.purchase_date_field.update()
            
        def on_warranty_date_change(e):
            self.warranty_field.value = e.control.value.strftime('%Y-%m-%d')
            self.warranty_field.update()
            
        def on_service_date_change(e):
            self.service_field.value = e.control.value.strftime('%Y-%m-%d')
            self.service_field.update()

        self.purchase_picker = ft.DatePicker(on_change=on_purchase_date_change)
        self.warranty_picker = ft.DatePicker(on_change=on_warranty_date_change)
        self.service_picker = ft.DatePicker(on_change=on_service_date_change)
        
        self.page.overlay.extend([self.purchase_picker, self.warranty_picker, self.service_picker])
        
        self.purchase_date_field.on_click = lambda _: self.page.open(self.purchase_picker)
        self.warranty_field.on_click = lambda _: self.page.open(self.warranty_picker)
        self.service_field.on_click = lambda _: self.page.open(self.service_picker)

        self.controls = [
            ft.Row([
                ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: self.page.go("/branch_dashboard")),
                ft.Text("Add New Equipment", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
            ]),
            ft.Divider(),
            ft.Container(
                content=ft.Column([
                    ft.Text("Equipment Details", size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_700),
                    ft.Container(height=10),
                    self.name_field,
                    ft.Row([
                        ft.Container(self.manufacturer_field, expand=True),
                        ft.Container(self.model_field, expand=True),
                    ], spacing=20),
                    ft.Row([
                        ft.Container(self.condition_field, expand=True),
                        ft.Container(self.purchase_date_field, expand=True),
                    ], spacing=20),
                    ft.Row([
                        ft.Container(self.warranty_field, expand=True),
                        ft.Container(self.service_field, expand=True),
                    ], spacing=20),
                    ft.Container(height=20),
                    ft.ElevatedButton(
                        "Add Equipment", 
                        icon=ft.Icons.SAVE, 
                        style=ft.ButtonStyle(
                            bgcolor=ft.Colors.ORANGE_600, 
                            color=ft.Colors.WHITE, 
                            padding=20,
                            shape=ft.RoundedRectangleBorder(radius=10)
                        ),
                        width=400,
                        on_click=self._save_equipment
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

    def _save_equipment(self, e):
        try:
            if not all([self.name_field.value, self.condition_field.value]):
                self.page.open(ft.SnackBar(ft.Text("Please fill in required fields"), bgcolor=ft.Colors.RED))
                return

            self.equipment_model.create_equipment(
                self.branch_id,
                self.name_field.value,
                self.manufacturer_field.value,
                self.model_field.value,
                self.purchase_date_field.value,
                self.warranty_field.value,
                self.condition_field.value,
                self.service_field.value
            )
            self.page.open(ft.SnackBar(ft.Text("Equipment added successfully"), bgcolor=ft.Colors.GREEN))
            self.page.go("/branch_dashboard")
        except Exception as ex:
            error_msg = str(ex)
            # Add specific error handling if needed, e.g. for unique serial numbers if applicable
            self.page.open(ft.SnackBar(ft.Text(f"Error: {error_msg}"), bgcolor=ft.Colors.RED))
