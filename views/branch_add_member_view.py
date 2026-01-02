import flet as ft
import datetime
from models.member_model import MemberModel
from models.membership_plan_model import MembershipPlanModel
from models.subscription_model import SubscriptionModel

class BranchAddMemberView(ft.View):
    def __init__(self, page: ft.Page, app_controller):
        super().__init__(route="/branch/add_member")
        self.page = page
        self.app_controller = app_controller
        self.member_model = MemberModel()
        self.plan_model = MembershipPlanModel()
        self.subscription_model = SubscriptionModel()
        self.bgcolor = ft.Colors.GREY_100
        self.padding = 20
        
        self.branch_id = self.app_controller.current_user['branch_id']

        # Fetch Plans
        self.plans = self.plan_model.get_all_plans()
        plan_options = [ft.dropdown.Option(key=str(p['plan_id']), text=f"{p['name']} (${p['fee']})") for p in self.plans]

        # Form Fields
        self.name_field = ft.TextField(label="Full Name", border_radius=10, prefix_icon=ft.Icons.PERSON)
        self.gender_field = ft.Dropdown(
            label="Gender", 
            border_radius=10, 
            prefix_icon=ft.Icons.PEOPLE,
            options=[
                ft.dropdown.Option("Male"),
                ft.dropdown.Option("Female"),
                ft.dropdown.Option("Other")
            ]
        )
        self.phone_field = ft.TextField(label="Phone Number", border_radius=10, prefix_icon=ft.Icons.PHONE)
        self.email_field = ft.TextField(label="Email Address", border_radius=10, prefix_icon=ft.Icons.EMAIL)
        self.address_field = ft.TextField(label="Address", border_radius=10, prefix_icon=ft.Icons.HOME, multiline=True, min_lines=2)
        self.plan_field = ft.Dropdown(
            label="Membership Plan", 
            border_radius=10, 
            prefix_icon=ft.Icons.CARD_MEMBERSHIP,
            options=plan_options,
            expand=True
        )
        self.discount_field = ft.TextField(label="Discount (%)", value="0", width=150, border_radius=10, prefix_icon=ft.Icons.PERCENT, keyboard_type=ft.KeyboardType.NUMBER)

        self.controls = [
            ft.Row([
                ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: self.page.go("/branch_dashboard")),
                ft.Text("Add New Member", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
            ]),
            ft.Divider(),
            ft.Container(
                content=ft.Column([
                    ft.Text("Member Details", size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_700),
                    ft.Container(height=10),
                    self.name_field,
                    ft.Row([
                        ft.Container(self.gender_field, expand=True),
                        ft.Container(self.phone_field, expand=True),
                    ], spacing=20),
                    self.email_field,
                    self.address_field,
                    ft.Row([
                        self.plan_field,
                        self.discount_field
                    ], spacing=20),
                    ft.Container(height=20),
                    ft.ElevatedButton(
                        "Register Member", 
                        icon=ft.Icons.SAVE, 
                        style=ft.ButtonStyle(
                            bgcolor=ft.Colors.GREEN_600, 
                            color=ft.Colors.WHITE, 
                            padding=20,
                            shape=ft.RoundedRectangleBorder(radius=10)
                        ),
                        width=400,
                        on_click=self._save_member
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

    def _save_member(self, e):
        try:
            if not all([self.name_field.value, self.gender_field.value, self.phone_field.value, self.email_field.value]):
                self.page.open(ft.SnackBar(ft.Text("Please fill in required fields"), bgcolor=ft.Colors.RED))
                return

            member_id = self.member_model.create_member(
                self.branch_id,
                int(self.plan_field.value) if self.plan_field.value else None,
                self.name_field.value,
                self.gender_field.value,
                self.phone_field.value,
                self.email_field.value,
                self.address_field.value,
                "Active",
                float(self.discount_field.value or 0)
            )
            
            if member_id and self.plan_field.value:
                plan_id = int(self.plan_field.value)
                plan = next((p for p in self.plans if p['plan_id'] == plan_id), None)
                if plan:
                    self.subscription_model.create_subscription(
                        member_id=member_id,
                        plan_id=plan_id,
                        start_date=datetime.date.today(),
                        payment_method="Cash",
                        amount=float(plan['fee']),
                        auto_renewal=False
                    )

            self.page.open(ft.SnackBar(ft.Text("Member added successfully"), bgcolor=ft.Colors.GREEN))
            self.page.go("/branch_dashboard")
        except Exception as ex:
            error_msg = str(ex)
            if "foreign key constraint" in error_msg:
                error_msg = "Invalid Membership Plan selected."
            elif "unique constraint" in error_msg:
                error_msg = "Email or Phone already exists."
            self.page.open(ft.SnackBar(ft.Text(f"Error: {error_msg}"), bgcolor=ft.Colors.RED))
