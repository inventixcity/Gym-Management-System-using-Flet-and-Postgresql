import flet as ft
import base64
import os
import datetime
from models.staff_model import StaffModel
from models.member_model import MemberModel
from models.equipment_model import EquipmentModel
from models.maintenance_model import MaintenanceModel
from models.subscription_model import SubscriptionModel
from models.membership_plan_model import MembershipPlanModel

class BranchDashboardView(ft.View):
    def __init__(self, page: ft.Page, app_controller):
        super().__init__(route="/branch_dashboard")
        self.page = page
        self.app_controller = app_controller
        self.bgcolor = ft.Colors.GREY_100
        self.padding = 20
        
        self.staff_model = StaffModel()
        self.member_model = MemberModel()
        self.equipment_model = EquipmentModel()
        self.maintenance_model = MaintenanceModel()
        self.subscription_model = SubscriptionModel()
        self.plan_model = MembershipPlanModel()
        
        self.branch_data = self.app_controller.current_user
        self.branch_id = self.branch_data['branch_id']
        branch_name = self.branch_data['name']
        
        # Load Lottie
        def load_lottie(filename):
            try:
                filepath = os.path.join("assets", filename)
                with open(filepath, "rb") as f:
                    return base64.b64encode(f.read()).decode("utf-8")
            except Exception as e:
                print(f"Error loading {filename}: {e}")
                return ""
                
        welcome_lottie = load_lottie("welcome.json")

        # Header
        header = ft.Row([
            ft.Column([
                ft.Text(f"Branch Portal: {branch_name}", size=32, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                ft.Text("Manage your local branch operations.", size=16, color=ft.Colors.GREY_600),
            ]),
            ft.Container(
                content=ft.Lottie(src_base64=welcome_lottie, width=150, height=100, fit=ft.ImageFit.CONTAIN) if welcome_lottie else None,
            ),
            ft.IconButton(icon=ft.Icons.LOGOUT, tooltip="Logout", on_click=lambda e: self.app_controller.logout())
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)

        # Tabs
        self.tabs = ft.Tabs(
            selected_index=0,
            animation_duration=300,
            tabs=[
                ft.Tab(text="Overview", icon=ft.Icons.DASHBOARD, content=self._build_overview_tab()),
                ft.Tab(text="Staff", icon=ft.Icons.PEOPLE, content=self._build_staff_tab()),
                ft.Tab(text="Members", icon=ft.Icons.CARD_MEMBERSHIP, content=self._build_members_tab()),
                ft.Tab(text="Equipment", icon=ft.Icons.FITNESS_CENTER, content=self._build_equipment_tab()),
                ft.Tab(text="Settings", icon=ft.Icons.SETTINGS, content=self._build_settings_tab()),
            ],
            expand=True
        )

        self.controls = [
            header,
            ft.Divider(),
            self.tabs
        ]

    def _change_tab(self, index):
        self.tabs.selected_index = index
        self.tabs.update()

    def _build_overview_tab(self):
        return ft.Container(
            content=ft.Column([
                ft.Row([
                    self._build_card("My Staff", ft.Icons.PEOPLE, ft.Colors.BLUE_400, "Manage your employees", 1),
                    self._build_card("My Members", ft.Icons.CARD_MEMBERSHIP, ft.Colors.GREEN_400, "View local members", 2),
                    self._build_card("Equipment", ft.Icons.FITNESS_CENTER, ft.Colors.ORANGE_400, "Track assets", 3),
                ], alignment=ft.MainAxisAlignment.SPACE_EVENLY),
                
                ft.Container(height=20),
                
                ft.Text("Recent Activity", size=20, weight=ft.FontWeight.BOLD),
                ft.Container(
                    content=ft.Column([
                        ft.ListTile(leading=ft.Icon(ft.Icons.INFO), title=ft.Text("System initialized")),
                        ft.ListTile(leading=ft.Icon(ft.Icons.CHECK_CIRCLE), title=ft.Text("Database connected")),
                    ]),
                    bgcolor=ft.Colors.WHITE,
                    padding=10,
                    border_radius=10
                )
            ], scroll=ft.ScrollMode.AUTO),
            padding=20
        )

    def _build_card(self, title, icon, color, subtitle, tab_index):
        return ft.Container(
            content=ft.Column([
                ft.Icon(icon, size=40, color=ft.Colors.WHITE),
                ft.Text(title, size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                ft.Text(subtitle, size=12, color=ft.Colors.WHITE70)
            ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            width=250,
            height=150,
            bgcolor=color,
            border_radius=15,
            padding=20,
            shadow=ft.BoxShadow(blur_radius=10, color=ft.Colors.with_opacity(0.2, ft.Colors.BLACK)),
            on_click=lambda e: self._change_tab(tab_index)
        )

    def _build_staff_tab(self):
        staff_list = self.staff_model.get_staff_by_branch(self.branch_id)
        
        columns = [
            ft.DataColumn(ft.Text("Name")),
            ft.DataColumn(ft.Text("Role")),
            ft.DataColumn(ft.Text("Phone")),
            ft.DataColumn(ft.Text("Email")),
            ft.DataColumn(ft.Text("Actions")),
        ]
        
        rows = []
        for staff in staff_list:
            rows.append(ft.DataRow(cells=[
                ft.DataCell(ft.Text(staff['name'])),
                ft.DataCell(ft.Text(staff['role'])),
                ft.DataCell(ft.Text(staff['phone'])),
                ft.DataCell(ft.Text(staff['email'])),
                ft.DataCell(ft.Row([
                    ft.IconButton(ft.Icons.EDIT, icon_color=ft.Colors.BLUE, tooltip="Edit Staff", 
                                  on_click=lambda e, s=staff: self._show_edit_staff_dialog(s)),
                    ft.IconButton(ft.Icons.DELETE, icon_color=ft.Colors.RED, tooltip="Delete Staff", 
                                  on_click=lambda e, s=staff: self._delete_staff(s['staff_id'])),
                ])),
            ]))
            
        return ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Text("Branch Staff", size=20, weight=ft.FontWeight.BOLD),
                    ft.ElevatedButton("Add Staff", icon=ft.Icons.ADD, on_click=self._show_add_staff_dialog)
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.DataTable(columns=columns, rows=rows, border=ft.border.all(1, ft.Colors.GREY_300), border_radius=10)
            ], scroll=ft.ScrollMode.AUTO),
            padding=20
        )

    def _show_add_staff_dialog(self, e):
        self.page.go("/branch/add_staff")

    def _show_edit_staff_dialog(self, staff):
        name_field = ft.TextField(label="Name", value=staff['name'])
        role_field = ft.Dropdown(label="Role", value=staff['role'], options=[
            ft.dropdown.Option("Trainer"),
            ft.dropdown.Option("Receptionist"),
            ft.dropdown.Option("Cleaner"),
            ft.dropdown.Option("Manager")
        ])
        phone_field = ft.TextField(label="Phone", value=staff['phone'])
        email_field = ft.TextField(label="Email", value=staff['email'])
        
        # Handle potential None values for salary and hire_date
        current_salary = staff.get('salary')
        if current_salary is None:
            current_salary = 0
            
        current_hire_date = staff.get('hire_date')
        if current_hire_date is None:
            current_hire_date = "2023-01-01"
        else:
            current_hire_date = str(current_hire_date)
            
        salary_field = ft.TextField(label="Salary", value=str(current_salary), keyboard_type=ft.KeyboardType.NUMBER)
        hire_date_field = ft.TextField(label="Hire Date", value=current_hire_date, read_only=True, icon=ft.Icons.CALENDAR_TODAY)
        
        def on_date_change(e):
            hire_date_field.value = e.control.value.strftime('%Y-%m-%d')
            hire_date_field.update()

        date_picker = ft.DatePicker(on_change=on_date_change)
        self.page.overlay.append(date_picker)
        # In newer Flet versions, pick_date() is used. If it fails, try open=True or similar.
        # Actually, for DatePicker, we usually call date_picker.pick_date()
        # If the user is getting AttributeError, maybe they are on an older version?
        # Or maybe it's not attached properly?
        # Let's try to use the open property if pick_date doesn't exist, but pick_date is standard.
        # Wait, the error says 'DatePicker' object has no attribute 'pick_date'.
        # This suggests the method name might be different or the object is not what we think.
        # In Flet < 0.21.0, it was different. But let's assume standard.
        # Actually, checking docs, it is pick_date().
        # Maybe the issue is how it's called.
        # Let's try a safer approach or check if we need to update flet.
        # Assuming we can't update flet easily, let's try to see if we can use open=True.
        # But wait, DatePicker is a dialog.
        # Let's try: date_picker.open = True; date_picker.update()
        
        hire_date_field.on_click = lambda _: self.page.open(date_picker)
        
        def update_staff(e):
            try:
                self.staff_model.update_staff(
                    staff['staff_id'],
                    self.branch_id,
                    name_field.value,
                    role_field.value,
                    phone_field.value,
                    email_field.value,
                    float(salary_field.value) if salary_field.value else 0,
                    hire_date_field.value
                )
                self.page.close(dialog)
                self._refresh_tabs()
                self.page.open(ft.SnackBar(ft.Text("Staff updated successfully"), bgcolor=ft.Colors.GREEN))
            except Exception as ex:
                self.page.open(ft.SnackBar(ft.Text(f"Error: {ex}"), bgcolor=ft.Colors.RED))

        def close_dialog(e):
            self.page.close(dialog)

        dialog = ft.AlertDialog(
            title=ft.Text("Edit Staff"),
            content=ft.Column([name_field, role_field, phone_field, email_field, salary_field, hire_date_field], height=400, scroll=ft.ScrollMode.AUTO),
            actions=[
                ft.TextButton("Cancel", on_click=close_dialog),
                ft.ElevatedButton("Update", on_click=update_staff)
            ]
        )
        self.page.open(dialog)

    def _delete_staff(self, staff_id):
        def confirm_delete(e):
            if self.staff_model.delete_staff(staff_id):
                self.page.close(dialog)
                self._refresh_tabs()
                self.page.open(ft.SnackBar(ft.Text("Staff deleted successfully"), bgcolor=ft.Colors.GREEN))
            else:
                self.page.open(ft.SnackBar(ft.Text("Error deleting staff. They may be referenced in other records."), bgcolor=ft.Colors.RED))

        def close_dialog(e):
            self.page.close(dialog)

        dialog = ft.AlertDialog(
            title=ft.Text("Confirm Delete"),
            content=ft.Text("Are you sure you want to delete this staff member?"),
            actions=[
                ft.TextButton("Cancel", on_click=close_dialog),
                ft.ElevatedButton("Delete", on_click=confirm_delete, bgcolor=ft.Colors.RED, color=ft.Colors.WHITE)
            ]
        )
        self.page.open(dialog)

    def _refresh_tabs(self):
        # Re-render the current tab content
        # This is a bit hacky, ideally we use state management, but for now we can just update the tabs content
        self.tabs.tabs[1].content = self._build_staff_tab()
        self.tabs.tabs[2].content = self._build_members_tab()
        self.tabs.tabs[3].content = self._build_equipment_tab()
        self.tabs.update()

    def _build_members_tab(self):
        members_list = self.member_model.get_members_by_branch(self.branch_id)
        
        columns = [
            ft.DataColumn(ft.Text("Name")),
            ft.DataColumn(ft.Text("Plan")),
            ft.DataColumn(ft.Text("Status")),
            ft.DataColumn(ft.Text("Phone")),
            ft.DataColumn(ft.Text("Join Date")),
            ft.DataColumn(ft.Text("Actions")),
        ]
        
        rows = []
        for member in members_list:
            rows.append(ft.DataRow(cells=[
                ft.DataCell(ft.Text(member['name'])),
                ft.DataCell(ft.Text(member.get('plan_name', 'N/A'))),
                ft.DataCell(ft.Text(member['status'])),
                ft.DataCell(ft.Text(member['phone'])),
                ft.DataCell(ft.Text(str(member['join_date']))),
                ft.DataCell(ft.Row([
                    ft.IconButton(ft.Icons.CARD_MEMBERSHIP, icon_color=ft.Colors.ORANGE, tooltip="Manage Subscriptions", 
                                  on_click=lambda e, m=member: self._show_subscription_dialog(m)),
                    ft.IconButton(ft.Icons.EDIT, icon_color=ft.Colors.BLUE, tooltip="Edit Member", 
                                  on_click=lambda e, m=member: self._show_edit_member_dialog(m)),
                    # Deleting members might be restricted or require cascading, let's allow it for now
                    ft.IconButton(ft.Icons.DELETE, icon_color=ft.Colors.RED, tooltip="Delete Member", 
                                  on_click=lambda e, m=member: self._delete_member(m['member_id'])),
                ])),
            ]))
            
        return ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Text("Branch Members", size=20, weight=ft.FontWeight.BOLD),
                    ft.ElevatedButton("Add Member", icon=ft.Icons.ADD, on_click=self._show_add_member_dialog)
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.DataTable(columns=columns, rows=rows, border=ft.border.all(1, ft.Colors.GREY_300), border_radius=10)
            ], scroll=ft.ScrollMode.AUTO),
            padding=20
        )

    def _show_add_member_dialog(self, e):
        self.page.go("/branch/add_member")

    def _show_edit_member_dialog(self, member):
        name_field = ft.TextField(label="Name", value=member['name'])
        phone_field = ft.TextField(label="Phone", value=member['phone'])
        email_field = ft.TextField(label="Email", value=member['email'])
        status_field = ft.Dropdown(label="Status", value=member['status'], options=[
            ft.dropdown.Option("Active"),
            ft.dropdown.Option("Inactive"),
            ft.dropdown.Option("Suspended")
        ])
        
        def update_member(e):
            try:
                self.member_model.update_member(
                    member['member_id'],
                    self.branch_id,
                    member['membership_plan_id'], # Keep existing plan
                    name_field.value,
                    member['gender'], # Keep existing
                    phone_field.value,
                    email_field.value,
                    member['address'], # Keep existing
                    status_field.value,
                    member['discount'] # Keep existing
                )
                self.page.close(dialog)
                self._refresh_tabs()
                self.page.open(ft.SnackBar(ft.Text("Member updated successfully"), bgcolor=ft.Colors.GREEN))
            except Exception as ex:
                self.page.open(ft.SnackBar(ft.Text(f"Error: {ex}"), bgcolor=ft.Colors.RED))

        def close_dialog(e):
            self.page.close(dialog)

        dialog = ft.AlertDialog(
            title=ft.Text("Edit Member"),
            content=ft.Column([name_field, phone_field, email_field, status_field], height=300),
            actions=[
                ft.TextButton("Cancel", on_click=close_dialog),
                ft.ElevatedButton("Update", on_click=update_member)
            ]
        )
        self.page.open(dialog)

    def _delete_member(self, member_id):
        def confirm_delete(e):
            if self.member_model.delete_member(member_id):
                self.page.close(dialog)
                self._refresh_tabs()
                self.page.open(ft.SnackBar(ft.Text("Member deleted successfully"), bgcolor=ft.Colors.GREEN))
            else:
                self.page.open(ft.SnackBar(ft.Text("Error deleting member. Check for related payments or attendance."), bgcolor=ft.Colors.RED))

        def close_dialog(e):
            self.page.close(dialog)

        dialog = ft.AlertDialog(
            title=ft.Text("Confirm Delete"),
            content=ft.Text("Are you sure you want to delete this member?"),
            actions=[
                ft.TextButton("Cancel", on_click=close_dialog),
                ft.ElevatedButton("Delete", on_click=confirm_delete, bgcolor=ft.Colors.RED, color=ft.Colors.WHITE)
            ]
        )
        self.page.open(dialog)
        
    def _build_equipment_tab(self):
        equipment_list = self.equipment_model.get_equipment_by_branch(self.branch_id)
        
        columns = [
            ft.DataColumn(ft.Text("Name")),
            ft.DataColumn(ft.Text("Manufacturer")),
            ft.DataColumn(ft.Text("Condition")),
            ft.DataColumn(ft.Text("Last Service")),
            ft.DataColumn(ft.Text("Actions")),
        ]
        
        rows = []
        for eq in equipment_list:
            rows.append(ft.DataRow(cells=[
                ft.DataCell(ft.Text(eq['name'])),
                ft.DataCell(ft.Text(eq.get('manufacturer', 'N/A'))),
                ft.DataCell(ft.Text(eq.get('condition', 'N/A'))),
                ft.DataCell(ft.Text(str(eq.get('last_service_date', 'N/A')))),
                ft.DataCell(ft.Row([
                    ft.IconButton(ft.Icons.BUILD, icon_color=ft.Colors.ORANGE, tooltip="Maintenance Logs", 
                                  on_click=lambda e, eq=eq: self._show_maintenance_logs(eq)),
                    ft.IconButton(ft.Icons.EDIT, icon_color=ft.Colors.BLUE, tooltip="Edit Equipment", 
                                  on_click=lambda e, eq=eq: self._show_edit_equipment_dialog(eq)),
                    ft.IconButton(ft.Icons.DELETE, icon_color=ft.Colors.RED, tooltip="Delete Equipment", 
                                  on_click=lambda e, eq=eq: self._delete_equipment(eq['equipment_id'])),
                ])),
            ]))
            
        return ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Text("Branch Equipment", size=20, weight=ft.FontWeight.BOLD),
                    ft.ElevatedButton("Add Equipment", icon=ft.Icons.ADD, on_click=self._show_add_equipment_dialog)
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.DataTable(columns=columns, rows=rows, border=ft.border.all(1, ft.Colors.GREY_300), border_radius=10)
            ], scroll=ft.ScrollMode.AUTO),
            padding=20
        )

    def _show_add_equipment_dialog(self, e):
        self.page.go("/branch/add_equipment")

    def _show_edit_equipment_dialog(self, eq):
        name_field = ft.TextField(label="Name", value=eq['name'])
        condition_field = ft.Dropdown(label="Condition", value=eq['condition'], options=[
            ft.dropdown.Option("New"),
            ft.dropdown.Option("Good"),
            ft.dropdown.Option("Fair"),
            ft.dropdown.Option("Poor")
        ])
        
        def update_equipment(e):
            try:
                # Handle potential None values
                purchase_date = str(eq.get('purchase_date')) if eq.get('purchase_date') else None
                warranty_expiry = str(eq.get('warranty_expiry')) if eq.get('warranty_expiry') else None
                last_service_date = str(eq.get('last_service_date')) if eq.get('last_service_date') else None

                self.equipment_model.update_equipment(
                    eq['equipment_id'],
                    self.branch_id,
                    name_field.value,
                    eq.get('manufacturer'),
                    eq.get('model_no'),
                    purchase_date,
                    warranty_expiry,
                    condition_field.value,
                    last_service_date
                )
                self.page.close(dialog)
                self._refresh_tabs()
                self.page.open(ft.SnackBar(ft.Text("Equipment updated successfully"), bgcolor=ft.Colors.GREEN))
            except Exception as ex:
                self.page.open(ft.SnackBar(ft.Text(f"Error: {ex}"), bgcolor=ft.Colors.RED))

        def close_dialog(e):
            self.page.close(dialog)

        dialog = ft.AlertDialog(
            title=ft.Text("Edit Equipment"),
            content=ft.Column([name_field, condition_field], height=200),
            actions=[
                ft.TextButton("Cancel", on_click=close_dialog),
                ft.ElevatedButton("Update", on_click=update_equipment)
            ]
        )
        self.page.open(dialog)

    def _delete_equipment(self, equipment_id):
        def confirm_delete(e):
            if self.equipment_model.delete_equipment(equipment_id):
                self.page.close(dialog)
                self._refresh_tabs()
                self.page.open(ft.SnackBar(ft.Text("Equipment deleted successfully"), bgcolor=ft.Colors.GREEN))
            else:
                self.page.open(ft.SnackBar(ft.Text("Error deleting equipment. Check for maintenance logs."), bgcolor=ft.Colors.RED))

        def close_dialog(e):
            self.page.close(dialog)

        dialog = ft.AlertDialog(
            title=ft.Text("Confirm Delete"),
            content=ft.Text("Are you sure you want to delete this equipment?"),
            actions=[
                ft.TextButton("Cancel", on_click=close_dialog),
                ft.ElevatedButton("Delete", on_click=confirm_delete, bgcolor=ft.Colors.RED, color=ft.Colors.WHITE)
            ]
        )
        self.page.open(dialog)

    def _build_settings_tab(self):
        current_password = ft.TextField(label="Current Password", password=True, can_reveal_password=True, width=300)
        new_password = ft.TextField(label="New Password", password=True, can_reveal_password=True, width=300)
        confirm_password = ft.TextField(label="Confirm New Password", password=True, can_reveal_password=True, width=300)
        
        def update_password(e):
            if new_password.value != confirm_password.value:
                self.page.open(ft.SnackBar(ft.Text("New passwords do not match"), bgcolor=ft.Colors.RED))
                return
            
            email = self.branch_data.get('email')
            
            if self.app_controller.branch_model.update_password(email, new_password.value):
                self.page.open(ft.SnackBar(ft.Text("Password updated successfully"), bgcolor=ft.Colors.GREEN))
                current_password.value = ""
                new_password.value = ""
                confirm_password.value = ""
                self.page.update()
            else:
                self.page.open(ft.SnackBar(ft.Text("Failed to update password"), bgcolor=ft.Colors.RED))

        return ft.Container(
            content=ft.Column([
                ft.Text("Account Settings", size=20, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                ft.Text("Change Password", size=16, weight=ft.FontWeight.BOLD),
                current_password,
                new_password,
                confirm_password,
                ft.ElevatedButton("Update Password", on_click=update_password)
            ]),
            padding=20,
            bgcolor=ft.Colors.WHITE,
            border_radius=10
        )

    def _show_subscription_dialog(self, member):
        subscriptions = self.subscription_model.get_member_subscriptions(member['member_id'])
        
        def close_dialog(e):
            self.page.close(dialog)

        def show_add_form(e):
            self.page.close(dialog)
            self._show_add_subscription_form(member)

        sub_list = ft.Column(spacing=10, scroll=ft.ScrollMode.AUTO, height=300)
        
        if not subscriptions:
            sub_list.controls.append(ft.Text("No subscriptions found.", color=ft.Colors.GREY))
        else:
            for sub in subscriptions:
                sub_list.controls.append(
                    ft.Container(
                        content=ft.Column([
                            ft.Row([
                                ft.Text(sub['plan_name'], weight=ft.FontWeight.BOLD),
                                ft.Row([
                                    ft.Container(
                                        content=ft.Text(sub['status'], size=10, color=ft.Colors.WHITE),
                                        bgcolor=ft.Colors.GREEN if sub['status'] == 'Active' else ft.Colors.RED,
                                        padding=5, border_radius=5
                                    ),
                                    ft.IconButton(ft.Icons.EDIT, icon_size=16, tooltip="Edit", 
                                                on_click=lambda _, s=sub: self._show_edit_subscription_form(s, member, dialog)),
                                    ft.IconButton(ft.Icons.DELETE, icon_size=16, icon_color=ft.Colors.RED, tooltip="Delete",
                                                on_click=lambda _, sid=sub['subscription_id']: self._delete_subscription(sid, member, dialog))
                                ])
                            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                            ft.Text(f"{sub['start_date']} to {sub['end_date']}", size=12),
                            ft.Text(f"Payment: {sub['payment_mode']}", size=12, color=ft.Colors.GREY)
                        ]),
                        padding=10,
                        border=ft.border.all(1, ft.Colors.GREY_300),
                        border_radius=5
                    )
                )

        dialog = ft.AlertDialog(
            title=ft.Text(f"Subscriptions for {member['name']}"),
            content=ft.Container(
                content=sub_list,
                width=400
            ),
            actions=[
                ft.TextButton("Add Subscription", on_click=show_add_form),
                ft.TextButton("Close", on_click=close_dialog)
            ],
        )
        self.page.open(dialog)

    def _delete_subscription(self, subscription_id, member, dialog):
        if self.subscription_model.delete_subscription(subscription_id):
            self.page.open(ft.SnackBar(ft.Text("Subscription deleted successfully"), bgcolor=ft.Colors.GREEN))
            self.page.close(dialog)
            self._show_subscription_dialog(member)
        else:
            self.page.open(ft.SnackBar(ft.Text("Error deleting subscription"), bgcolor=ft.Colors.RED))

    def _show_add_subscription_form(self, member):
        plans = self.plan_model.get_all_plans()
        plan_options = [ft.dropdown.Option(key=str(p['plan_id']), text=f"{p['name']} (${p['fee']})") for p in plans]
        
        plan_dropdown = ft.Dropdown(label="Select Plan", options=plan_options, width=float('inf'))
        start_date_field = ft.TextField(label="Start Date", value=str(datetime.date.today()), read_only=True, width=float('inf'))
        
        def on_date_change(e):
            if e.control.value:
                start_date_field.value = e.control.value.strftime("%Y-%m-%d")
                start_date_field.update()

        date_picker = ft.DatePicker(
            on_change=on_date_change,
            first_date=datetime.datetime(2000, 1, 1),
            last_date=datetime.datetime(2050, 12, 31),
        )
        
        start_date_field.on_click = lambda _: self.page.open(date_picker)

        payment_method_dropdown = ft.Dropdown(
            label="Payment Method", 
            options=[
                ft.dropdown.Option("Cash"),
                ft.dropdown.Option("Card"),
                ft.dropdown.Option("Transfer")
            ],
            width=float('inf'),
            value="Cash"
        )
        
        amount_field = ft.TextField(label="Amount Paid", keyboard_type=ft.KeyboardType.NUMBER, width=float('inf'))
        auto_renewal_switch = ft.Switch(label="Auto Renewal", value=False)
        
        def on_plan_change(e):
            selected_plan_id = plan_dropdown.value
            if selected_plan_id:
                plan = next((p for p in plans if str(p['plan_id']) == selected_plan_id), None)
                if plan:
                    discount = float(member['discount']) if member['discount'] else 0
                    fee = float(plan['fee'])
                    final_amount = fee - (fee * discount / 100)
                    amount_field.value = f"{final_amount:.2f}"
                    amount_field.update()

        plan_dropdown.on_change = on_plan_change

        def save_subscription(e):
            if not plan_dropdown.value:
                plan_dropdown.error_text = "Required"
                plan_dropdown.update()
                return
            
            try:
                self.subscription_model.create_subscription(
                    member_id=member['member_id'],
                    plan_id=int(plan_dropdown.value),
                    start_date=start_date_field.value,
                    payment_method=payment_method_dropdown.value,
                    amount=float(amount_field.value),
                    auto_renewal=auto_renewal_switch.value
                )
                self.page.close(dialog)
                self._show_success_dialog("Subscription Created!", on_dismiss=lambda: self._show_subscription_dialog(member))
            except Exception as ex:
                self.page.open(ft.SnackBar(ft.Text(f"Error: {str(ex)}"), bgcolor=ft.Colors.RED))
                self.page.update()

        def close_dialog(e):
            self.page.close(dialog)
            self._show_subscription_dialog(member)

        dialog = ft.AlertDialog(
            title=ft.Text("New Subscription"),
            content=ft.Column([
                plan_dropdown,
                start_date_field,
                payment_method_dropdown,
                amount_field,
                auto_renewal_switch
            ], tight=True, width=400),
            actions=[
                ft.ElevatedButton("Create", on_click=save_subscription),
                ft.TextButton("Cancel", on_click=close_dialog)
            ]
        )
        self.page.open(dialog)

    def _show_edit_subscription_form(self, subscription, member, parent_dialog):
        self.page.close(parent_dialog)
        
        plans = self.plan_model.get_all_plans()
        plan_options = [ft.dropdown.Option(key=str(p['plan_id']), text=p['name']) for p in plans]
        
        plan_dropdown = ft.Dropdown(label="Plan", options=plan_options, value=str(subscription['plan_id']), width=float('inf'))
        
        start_date_val = subscription['start_date']
        if isinstance(start_date_val, str): start_date_val = datetime.datetime.strptime(start_date_val, "%Y-%m-%d").date()
        
        end_date_val = subscription['end_date']
        if isinstance(end_date_val, str): end_date_val = datetime.datetime.strptime(end_date_val, "%Y-%m-%d").date()

        start_date_field = ft.TextField(label="Start Date", value=str(start_date_val), read_only=True, width=float('inf'))
        end_date_field = ft.TextField(label="End Date", value=str(end_date_val), read_only=True, width=float('inf'))

        def create_date_picker(field, initial_date):
            def on_change(e):
                if e.control.value:
                    field.value = e.control.value.strftime("%Y-%m-%d")
                    field.update()
            
            picker = ft.DatePicker(
                on_change=on_change,
                first_date=datetime.datetime(2000, 1, 1),
                last_date=datetime.datetime(2050, 12, 31),
                value=initial_date
            )
            field.on_click = lambda _: self.page.open(picker)
            return picker

        create_date_picker(start_date_field, start_date_val)
        create_date_picker(end_date_field, end_date_val)

        payment_mode_dropdown = ft.Dropdown(
            label="Payment Mode", 
            options=[ft.dropdown.Option("Cash"), ft.dropdown.Option("Card"), ft.dropdown.Option("Transfer")],
            value=subscription['payment_mode'],
            width=float('inf')
        )
        
        status_dropdown = ft.Dropdown(
            label="Status", 
            options=[ft.dropdown.Option("Active"), ft.dropdown.Option("Expired"), ft.dropdown.Option("Cancelled")],
            value=subscription['status'],
            width=float('inf')
        )
        
        auto_renewal_switch = ft.Switch(label="Auto Renewal", value=subscription['auto_renewal'])

        def save_changes(e):
            try:
                self.subscription_model.update_subscription(
                    subscription_id=subscription['subscription_id'],
                    plan_id=int(plan_dropdown.value),
                    start_date=start_date_field.value,
                    end_date=end_date_field.value,
                    payment_mode=payment_mode_dropdown.value,
                    auto_renewal=auto_renewal_switch.value,
                    status=status_dropdown.value
                )
                self.page.close(dialog)
                self._show_success_dialog("Subscription Updated!", on_dismiss=lambda: self._show_subscription_dialog(member))
            except Exception as ex:
                self.page.open(ft.SnackBar(ft.Text(f"Error: {str(ex)}"), bgcolor=ft.Colors.RED))
                self.page.update()

        def close_dialog(e):
            self.page.close(dialog)
            self._show_subscription_dialog(member)

        dialog = ft.AlertDialog(
            title=ft.Text("Edit Subscription"),
            content=ft.Column([
                plan_dropdown,
                start_date_field,
                end_date_field,
                payment_mode_dropdown,
                status_dropdown,
                auto_renewal_switch
            ], tight=True, width=400),
            actions=[
                ft.ElevatedButton("Save", on_click=save_changes),
                ft.TextButton("Cancel", on_click=close_dialog)
            ]
        )
        self.page.open(dialog)

    def _show_maintenance_logs(self, equipment):
        def load_logs():
            logs = self.maintenance_model.get_maintenance_by_equipment(equipment['equipment_id'])
            log_list.controls = [
                ft.Container(
                    content=ft.Column([
                        ft.Row([
                            ft.Text(f"Date: {l['service_date']}", weight=ft.FontWeight.BOLD),
                            ft.Text(f"Cost: ${l['cost']}", color=ft.Colors.GREEN),
                        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                        ft.Text(f"Technician: {l['technician_name'] or 'N/A'}"),
                        ft.Text(f"Remarks: {l['remarks'] or '-'}"),
                        ft.Text(f"Next Due: {l['next_due_date'] or '-'}", size=12, color=ft.Colors.GREY),
                        ft.Row([
                            ft.IconButton(ft.Icons.DELETE, icon_color=ft.Colors.RED, icon_size=20,
                                        on_click=lambda _, lid=l['log_id']: delete_log(lid))
                        ], alignment=ft.MainAxisAlignment.END)
                    ]),
                    padding=10,
                    border=ft.border.all(1, ft.Colors.GREY_300),
                    border_radius=5,
                    bgcolor=ft.Colors.GREY_50
                ) for l in logs
            ]
            if not logs:
                log_list.controls = [ft.Text("No maintenance records found.")]
            
            if log_list.page:
                log_list.update()

        def delete_log(log_id):
            if self.maintenance_model.delete_maintenance_log(log_id):
                load_logs()
            else:
                self.page.open(ft.SnackBar(ft.Text("Error deleting log"), bgcolor=ft.Colors.RED))

        log_list = ft.Column(scroll=ft.ScrollMode.AUTO, height=300)
        load_logs()

        def show_add_form(e):
            self._show_add_maintenance_form(equipment, on_success=load_logs)

        dialog = ft.AlertDialog(
            title=ft.Text(f"Maintenance: {equipment['name']}"),
            content=ft.Container(
                content=ft.Column([
                    ft.ElevatedButton("Add Maintenance Record", icon=ft.Icons.ADD, on_click=show_add_form),
                    ft.Divider(),
                    log_list
                ], tight=True),
                width=500
            ),
            actions=[
                ft.TextButton("Close", on_click=lambda _: self.page.close(dialog))
            ]
        )
        self.page.open(dialog)

    def _show_add_maintenance_form(self, equipment, on_success):
        service_date_field = ft.TextField(label="Service Date", value=str(datetime.date.today()), read_only=True, width=float('inf'))
        
        def on_date_change(e):
            service_date_field.value = e.control.value.strftime("%Y-%m-%d")
            service_date_field.update()

        date_picker = ft.DatePicker(
            on_change=on_date_change,
            first_date=datetime.datetime(2020, 1, 1),
            last_date=datetime.datetime(2030, 12, 31),
        )
        
        service_date_field.on_click = lambda _: self.page.open(date_picker)

        cost_field = ft.TextField(label="Cost", keyboard_type=ft.KeyboardType.NUMBER, width=float('inf'))
        technician_field = ft.TextField(label="Technician Name", width=float('inf'))
        remarks_field = ft.TextField(label="Remarks", multiline=True, width=float('inf'))
        
        next_due_field = ft.TextField(label="Next Due Date", read_only=True, width=float('inf'))
        
        def on_next_date_change(e):
            next_due_field.value = e.control.value.strftime("%Y-%m-%d")
            next_due_field.update()

        next_date_picker = ft.DatePicker(
            on_change=on_next_date_change,
            first_date=datetime.datetime(2020, 1, 1),
            last_date=datetime.datetime(2030, 12, 31),
        )
        
        next_due_field.on_click = lambda _: self.page.open(next_date_picker)

        def save_log(e):
            try:
                self.maintenance_model.create_maintenance_log(
                    equipment_id=equipment['equipment_id'],
                    staff_id=None, 
                    service_date=service_date_field.value,
                    cost=float(cost_field.value) if cost_field.value else 0,
                    technician_name=technician_field.value,
                    remarks=remarks_field.value,
                    next_due_date=next_due_field.value if next_due_field.value else None
                )
                self.page.close(dialog)
                on_success()
            except Exception as ex:
                self.page.open(ft.SnackBar(ft.Text(f"Error: {str(ex)}"), bgcolor=ft.Colors.RED))

        def close_dialog(e):
            self.page.close(dialog)

        dialog = ft.AlertDialog(
            title=ft.Text("Add Maintenance Record"),
            content=ft.Column([
                service_date_field,
                cost_field,
                technician_field,
                remarks_field,
                next_due_field
            ], tight=True, width=400),
            actions=[
                ft.ElevatedButton("Save", on_click=save_log),
                ft.TextButton("Cancel", on_click=close_dialog)
            ]
        )
        self.page.open(dialog)

    def _show_success_dialog(self, message, on_dismiss=None):
        def close_dialog(e):
            self.page.close(dialog)
            if on_dismiss:
                on_dismiss()

        dialog = ft.AlertDialog(
            title=ft.Text("Success"),
            content=ft.Text(message),
            actions=[
                ft.TextButton("OK", on_click=close_dialog)
            ]
        )
        self.page.open(dialog)
