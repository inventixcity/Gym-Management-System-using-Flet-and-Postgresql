import threading
import flet as ft
from controllers.dashboard_controller import DashboardController
import datetime
import re
import base64
import os

class DashboardView(ft.View):
    def __init__(self, page: ft.Page, app_controller=None):
        super().__init__(route="/dashboard")
        self.app_controller = app_controller
        self.controller = DashboardController(page)
        self.bgcolor = ft.Colors.GREY_100
        self.padding = 0
        
        # State
        self.selected_nav_index = 0
        self.refresh_timer = None
        
        # UI Components
        # UI Components
        self.sidebar = self._build_sidebar()
        self.content_area = ft.Container(expand=True, padding=20)
        
        self.controls = [
            ft.Row(
                controls=[
                    self.sidebar,
                    ft.Container(width=1, bgcolor=ft.Colors.GREY_300),
                    self.content_area,
                ],
                expand=True,
            )
        ]

    def did_mount(self):
        # Load content after view is mounted to the page
        self._load_overview_view(update_view=True)

    def _load_lottie(self, filename):
        try:
            filepath = os.path.join("assets", filename)
            with open(filepath, "rb") as f:
                return base64.b64encode(f.read()).decode("utf-8")
        except Exception as e:
            print(f"Error loading {filename}: {e}")
            return None

    def _build_sidebar(self):
        return ft.Container(
            width=250,
            bgcolor=ft.Colors.WHITE,
            padding=20,
            content=ft.Column(
                controls=[
                    ft.Text("FitTrack Pro", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                    ft.Divider(),
                    self._build_nav_item(0, ft.Icons.DASHBOARD, "Overview"),
                    self._build_nav_item(1, ft.Icons.PEOPLE, "Staff Management"),
                    self._build_nav_item(2, ft.Icons.BUSINESS, "Branches"),
                    self._build_nav_item(3, ft.Icons.CARD_MEMBERSHIP, "Members"),
                    self._build_nav_item(4, ft.Icons.FITNESS_CENTER, "Equipment"),
                    self._build_nav_item(5, ft.Icons.LOYALTY, "Membership Plans"),
                    self._build_nav_item(6, ft.Icons.PAYMENT, "Payments"),
                    self._build_nav_item(7, ft.Icons.CLASS_, "Classes"),
                    self._build_nav_item(8, ft.Icons.ACCESS_TIME, "Attendance"),
                    self._build_nav_item(9, ft.Icons.LOCK_RESET, "Password Requests"),
                    ft.Container(expand=True),
                    ft.Divider(),
                    ft.Container(
                        content=ft.Row([
                            ft.Icon(ft.Icons.LOGOUT, color=ft.Colors.RED_400),
                            ft.Text("Logout", size=16, color=ft.Colors.RED_400),
                        ]),
                        padding=10,
                        on_click=lambda e: self.app_controller.logout(),
                        border_radius=10,
                        ink=True,
                    )
                ]
            )
        )

    def _build_nav_item(self, index, icon, label):
        is_selected = self.selected_nav_index == index
        return ft.Container(
            content=ft.Row([
                ft.Icon(icon, color=ft.Colors.BLUE_600 if is_selected else ft.Colors.GREY_500),
                ft.Text(label, size=16, color=ft.Colors.BLUE_600 if is_selected else ft.Colors.GREY_700, weight=ft.FontWeight.W_500 if is_selected else ft.FontWeight.NORMAL),
            ]),
            padding=10,
            border_radius=10,
            bgcolor=ft.Colors.BLUE_50 if is_selected else None,
            on_click=lambda e: self._on_nav_change(index),
        )

    def _on_nav_change(self, index):
        self._cancel_refresh_timer()
        self.selected_nav_index = index
        self.sidebar.content.controls = [
            self.sidebar.content.controls[0], # Title
            self.sidebar.content.controls[1], # Divider
            self._build_nav_item(0, ft.Icons.DASHBOARD, "Overview"),
            self._build_nav_item(1, ft.Icons.PEOPLE, "Staff Management"),
            self._build_nav_item(2, ft.Icons.BUSINESS, "Branches"),
            self._build_nav_item(3, ft.Icons.CARD_MEMBERSHIP, "Members"),
            self._build_nav_item(4, ft.Icons.FITNESS_CENTER, "Equipment"),
            self._build_nav_item(5, ft.Icons.LOYALTY, "Membership Plans"),
            self._build_nav_item(6, ft.Icons.PAYMENT, "Payments"),
            self._build_nav_item(7, ft.Icons.CLASS_, "Classes"),
            self._build_nav_item(8, ft.Icons.ACCESS_TIME, "Attendance"),
            self._build_nav_item(9, ft.Icons.LOCK_RESET, "Password Requests"),
            ft.Container(expand=True),
            ft.Divider(),
            ft.Container(
                content=ft.Row([
                    ft.Icon(ft.Icons.LOGOUT, color=ft.Colors.RED_400),
                    ft.Text("Logout", size=16, color=ft.Colors.RED_400),
                ]),
                padding=10,
                on_click=lambda e: self.app_controller.logout(),
                border_radius=10,
                ink=True,
            )
        ]
        self.sidebar.update()
        
        if index == 0:
            self._load_overview_view()
        elif index == 1:
            self._load_staff_view()
        elif index == 2:
            self._load_branch_view()
        elif index == 3:
            self._load_member_view()
        elif index == 4:
            self._load_equipment_view()
        elif index == 5:
            self._load_membership_plan_view()
        elif index == 6:
            self._load_payment_view()
        elif index == 7:
            self._load_class_view()
        elif index == 8:
            self._load_attendance_view()
        elif index == 9:
            self._load_password_requests_view()
        else:
            self.content_area.content = ft.Text(f"Placeholder for {index}")
            self.page.update()

    def _cancel_refresh_timer(self):
        if self.refresh_timer:
            self.refresh_timer.cancel()
            self.refresh_timer = None

    def _schedule_refresh(self):
        self._cancel_refresh_timer()
        # Auto-refresh disabled to prevent scroll reset and lag
        # if self.selected_nav_index == 0:
        #     self.refresh_timer = threading.Timer(60.0, self._load_overview_view)
        #     self.refresh_timer.start()

    def _load_overview_view(self, update_view=True):
        print("Loading Overview View...")
        try:
            analytics = self.controller.get_analytics_data()
            revenue_data = analytics.get('revenue_by_branch', [])
            plan_data = analytics.get('members_by_plan', [])
            status_data = analytics.get('member_status', [])
            popular_classes = analytics.get('popular_classes', [])
            peak_hours = analytics.get('peak_hours', [])
            upcoming_maintenance = analytics.get('upcoming_maintenance', [])
        except Exception as e:
            print(f"Error fetching analytics: {e}")
            revenue_data = []
            plan_data = []
            status_data = []
            popular_classes = []
            peak_hours = []
            upcoming_maintenance = []

        # Load Lottie
        welcome_lottie = self._load_lottie("welcome.json")
        track_lottie = self._load_lottie("track.json")

        # Revenue Chart
        revenue_chart = ft.BarChart(
            bar_groups=[
                ft.BarChartGroup(
                    x=i,
                    bar_rods=[
                        ft.BarChartRod(
                            from_y=0,
                            to_y=float(r['total_revenue'] or 0),
                            width=40,
                            color=ft.Colors.BLUE_400,
                            tooltip=f"{r['branch_name']}\n${float(r['total_revenue'] or 0):,.2f}",
                            border_radius=ft.border_radius.vertical(top=10),
                        ),
                    ],
                ) for i, r in enumerate(revenue_data)
            ],
            border=ft.border.all(1, ft.Colors.TRANSPARENT),
            left_axis=ft.ChartAxis(
                labels_size=40, title=ft.Text("Revenue ($)", size=14, weight=ft.FontWeight.BOLD), title_size=30,
                show_labels=True,
            ),
            bottom_axis=ft.ChartAxis(
                labels=[
                    ft.ChartAxisLabel(
                        value=i, label=ft.Container(ft.Text(r['branch_name'], size=12, weight=ft.FontWeight.BOLD), padding=10)
                    ) for i, r in enumerate(revenue_data)
                ],
                labels_size=40,
            ),
            horizontal_grid_lines=ft.ChartGridLines(
                color=ft.Colors.GREY_100, width=1, dash_pattern=[3, 3]
            ),
            tooltip_bgcolor=ft.Colors.BLUE_GREY_900,
            max_y=max([float(r['total_revenue'] or 0) for r in revenue_data]) * 1.2 if revenue_data else 1000,
            interactive=True,
            expand=True,
        )

        # Plan Distribution Chart (Pie)
        plan_chart = ft.PieChart(
            sections=[
                ft.PieChartSection(
                    value=p['member_count'],
                    title=f"{p['member_count']}",
                    title_style=ft.TextStyle(size=14, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
                    color=c,
                    radius=100,
                    badge=ft.Container(
                        ft.Text(p['name'], size=10, weight=ft.FontWeight.BOLD),
                        bgcolor=ft.Colors.with_opacity(0.8, ft.Colors.WHITE),
                        padding=5,
                        border_radius=5,
                    ),
                    badge_position=0.9,
                ) for p, c in zip(plan_data, [ft.Colors.BLUE_400, ft.Colors.RED_400, ft.Colors.GREEN_400, ft.Colors.ORANGE_400, ft.Colors.PURPLE_400])
            ],
            sections_space=2,
            center_space_radius=40,
            expand=True,
        )

        # Status Distribution Chart (Pie)
        status_chart = ft.PieChart(
            sections=[
                ft.PieChartSection(
                    value=s['count'],
                    title=f"{s['count']}",
                    title_style=ft.TextStyle(size=14, color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
                    color=ft.Colors.GREEN_400 if s['status'] == 'Active' else ft.Colors.RED_400,
                    radius=80,
                    badge=ft.Container(
                        ft.Text(s['status'], size=10, weight=ft.FontWeight.BOLD),
                        bgcolor=ft.Colors.with_opacity(0.8, ft.Colors.WHITE),
                        padding=5,
                        border_radius=5,
                    ),
                    badge_position=0.9,
                ) for s in status_data
            ],
            sections_space=2,
            center_space_radius=40,
            expand=True,
        )

        # Popular Classes List
        popular_classes_list = ft.ListView(
            controls=[
                ft.ListTile(
                    leading=ft.Icon(ft.Icons.STAR, color=ft.Colors.AMBER),
                    title=ft.Text(c['class_name'], weight=ft.FontWeight.BOLD),
                    subtitle=ft.Text(f"{c['attendance_count']} attendees"),
                ) for c in popular_classes
            ],
            height=200
        )

        # Peak Hours Chart
        peak_hours_chart = ft.LineChart(
            data_series=[
                ft.LineChartData(
                    data_points=[
                        ft.LineChartDataPoint(float(h['hour_of_day']), float(h['checkin_count'])) for h in peak_hours
                    ],
                    stroke_width=3,
                    color=ft.Colors.PURPLE_400,
                    curved=True,
                    stroke_cap_round=True,
                )
            ],
            border=ft.border.all(1, ft.Colors.TRANSPARENT),
            left_axis=ft.ChartAxis(
                labels_size=40, title=ft.Text("Check-ins", size=12, weight=ft.FontWeight.BOLD),
                show_labels=True,
            ),
            bottom_axis=ft.ChartAxis(
                labels=[
                    ft.ChartAxisLabel(
                        value=i, label=ft.Container(ft.Text(f"{i:02d}:00", size=10), padding=5)
                    ) for i in range(6, 23, 2) # Show labels every 2 hours from 6am to 10pm
                ],
                labels_size=30,
            ),
            tooltip_bgcolor=ft.Colors.BLUE_GREY_900,
            min_y=0,
            max_y=max([float(h['checkin_count']) for h in peak_hours]) * 1.2 if peak_hours else 10,
            min_x=6,
            max_x=22,
            interactive=True,
            expand=True,
        )

        # Upcoming Maintenance List
        maintenance_list = ft.ListView(
            controls=[
                ft.ListTile(
                    leading=ft.Icon(ft.Icons.BUILD, color=ft.Colors.ORANGE),
                    title=ft.Text(m['equipment_name'], weight=ft.FontWeight.BOLD),
                    subtitle=ft.Text(f"Due: {m['next_due_date']} ({m['technician_name'] or 'Unassigned'})"),
                ) for m in upcoming_maintenance
            ],
            height=200
        )

        user_name = self.app_controller.current_user['name'].split(' ')[0] if self.app_controller and self.app_controller.current_user else "Admin"

        self.content_area.content = ft.Column(
            controls=[
                ft.Row([
                    ft.Column([
                        ft.Text(f"Welcome Back, {user_name}!", size=32, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                        ft.Text("Here's what's happening in your gym today.", size=16, color=ft.Colors.GREY_600),
                    ]),
                    ft.Row([
                        ft.IconButton(icon=ft.Icons.REFRESH, on_click=lambda _: self._load_overview_view(), tooltip="Refresh Data"),
                        ft.Container(
                            content=ft.Lottie(src_base64=welcome_lottie, width=200, height=150, fit=ft.ImageFit.CONTAIN) if welcome_lottie else None,
                        )
                    ])
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                
                ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
                
                ft.Row([
                    ft.Container(
                        content=ft.Column([
                            ft.Row([
                                ft.Icon(ft.Icons.BAR_CHART, color=ft.Colors.BLUE_600),
                                ft.Text("Revenue by Branch", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                            ]),
                            ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
                            ft.Container(revenue_chart, height=300, padding=10),
                        ]),
                        bgcolor=ft.Colors.WHITE,
                        padding=25,
                        border_radius=20,
                        expand=2,
                        shadow=ft.BoxShadow(
                            spread_radius=1,
                            blur_radius=15,
                            color=ft.Colors.with_opacity(0.08, ft.Colors.BLACK),
                            offset=ft.Offset(0, 4)
                        )
                    ),
                    ft.Container(
                        content=ft.Column([
                            ft.Row([
                                ft.Icon(ft.Icons.PIE_CHART, color=ft.Colors.ORANGE_600),
                                ft.Text("Members by Plan", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                            ]),
                            ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
                            ft.Container(plan_chart, height=300),
                        ]),
                        bgcolor=ft.Colors.WHITE,
                        padding=25,
                        border_radius=20,
                        expand=1,
                        shadow=ft.BoxShadow(
                            spread_radius=1,
                            blur_radius=15,
                            color=ft.Colors.with_opacity(0.08, ft.Colors.BLACK),
                            offset=ft.Offset(0, 4)
                        )
                    ),
                ], height=450),
                
                ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
                
                ft.Row([
                    ft.Container(
                        content=ft.Column([
                            ft.Row([
                                ft.Icon(ft.Icons.DONUT_LARGE, color=ft.Colors.GREEN_600),
                                ft.Text("Member Status", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                            ]),
                            ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
                            ft.Container(status_chart, height=250),
                        ]),
                        bgcolor=ft.Colors.WHITE,
                        padding=25,
                        border_radius=20,
                        expand=1,
                        shadow=ft.BoxShadow(
                            spread_radius=1,
                            blur_radius=15,
                            color=ft.Colors.with_opacity(0.08, ft.Colors.BLACK),
                            offset=ft.Offset(0, 4)
                        )
                    ),
                    ft.Container(
                        content=ft.Column([
                            ft.Row([
                                ft.Icon(ft.Icons.TRENDING_UP, color=ft.Colors.PURPLE_600),
                                ft.Text("Peak Hours", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                            ]),
                            ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
                            ft.Container(peak_hours_chart, height=250),
                        ]),
                        bgcolor=ft.Colors.WHITE,
                        padding=25,
                        border_radius=20,
                        expand=2,
                        shadow=ft.BoxShadow(
                            spread_radius=1,
                            blur_radius=15,
                            color=ft.Colors.with_opacity(0.08, ft.Colors.BLACK),
                            offset=ft.Offset(0, 4)
                        )
                    ),
                ], height=350),

                ft.Divider(height=20, color=ft.Colors.TRANSPARENT),

                ft.Row([
                    ft.Container(
                        content=ft.Column([
                            ft.Row([
                                ft.Icon(ft.Icons.STAR, color=ft.Colors.AMBER_600),
                                ft.Text("Popular Classes", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                            ]),
                            ft.Divider(height=10, color=ft.Colors.TRANSPARENT),
                            popular_classes_list
                        ]),
                        bgcolor=ft.Colors.WHITE,
                        padding=25,
                        border_radius=20,
                        expand=1,
                        shadow=ft.BoxShadow(
                            spread_radius=1,
                            blur_radius=15,
                            color=ft.Colors.with_opacity(0.08, ft.Colors.BLACK),
                            offset=ft.Offset(0, 4)
                        )
                    ),
                    ft.Container(
                        content=ft.Column([
                            ft.Row([
                                ft.Icon(ft.Icons.BUILD, color=ft.Colors.ORANGE_600),
                                ft.Text("Upcoming Maintenance", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                            ]),
                            ft.Divider(height=10, color=ft.Colors.TRANSPARENT),
                            maintenance_list
                        ]),
                        bgcolor=ft.Colors.WHITE,
                        padding=25,
                        border_radius=20,
                        expand=1,
                        shadow=ft.BoxShadow(
                            spread_radius=1,
                            blur_radius=15,
                            color=ft.Colors.with_opacity(0.08, ft.Colors.BLACK),
                            offset=ft.Offset(0, 4)
                        )
                    ),
                ], height=300),
            ],
            scroll=ft.ScrollMode.AUTO,
            expand=True
        )

        if self.page and update_view:
            self.page.update()
        
        self._schedule_refresh()

    def _load_staff_view(self, update_view=True, search_term=""):
        print("Loading Staff View...")
        try:
            if search_term:
                staff_list = self.controller.search_staff(search_term)
            else:
                staff_list = self.controller.get_all_staff()
            print(f"Fetched {len(staff_list)} staff members")
        except Exception as e:
            print(f"Error fetching staff: {e}")
            staff_list = []
        
        search_field = ft.TextField(
            hint_text="Search staff...",
            prefix_icon=ft.Icons.SEARCH,
            on_submit=lambda e: self._load_staff_view(search_term=e.control.value),
            width=300,
            border_radius=20,
            content_padding=10,
            value=search_term
        )

        data_table = ft.DataTable(
            
            border=ft.border.all(1, ft.Colors.GREY_300),
            border_radius=10,
            vertical_lines=ft.border.BorderSide(1, ft.Colors.GREY_200),
            horizontal_lines=ft.border.BorderSide(1, ft.Colors.GREY_200),
            heading_row_color=ft.Colors.BLUE_50,
            columns=[
                ft.DataColumn(ft.Text("ID")),
                ft.DataColumn(ft.Text("Name")),
                ft.DataColumn(ft.Text("Role")),
                ft.DataColumn(ft.Text("Branch")),
                ft.DataColumn(ft.Text("Phone")),
                ft.DataColumn(ft.Text("Email")),
                ft.DataColumn(ft.Text("Salary")),
                ft.DataColumn(ft.Text("Actions")),
            ],
            rows=[
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(s['staff_id']))),
                        ft.DataCell(ft.Text(s['name'])),
                        ft.DataCell(ft.Text(s['role'])),
                        ft.DataCell(ft.Text(s['branch_name'] or "N/A")),
                        ft.DataCell(ft.Text(s['phone'])),
                        ft.DataCell(ft.Text(s['email'] or "N/A")),
                        ft.DataCell(ft.Text(f"${s['salary']}")),
                        ft.DataCell(ft.Row([
                            ft.IconButton(ft.Icons.EDIT, icon_color=ft.Colors.BLUE, tooltip="Edit Staff",
                                        on_click=lambda e, s=s: self._show_staff_form(s)),
                            ft.IconButton(ft.Icons.DELETE, icon_color=ft.Colors.RED, tooltip="Delete Staff", 
                                        on_click=lambda e, id=s['staff_id']: self._delete_staff(id))
                        ])),
                    ]
                ) for s in staff_list
            ],
        )

        self.content_area.content = ft.Column(
            controls=[
                ft.Row([
                    ft.Text("Staff Management", size=28, weight=ft.FontWeight.BOLD),
                    ft.Row([
                        search_field,
                        ft.ElevatedButton("Add Staff", icon=ft.Icons.ADD, on_click=lambda e: self._show_staff_form(None))
                    ])
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Divider(),
                ft.Column([ft.Row([data_table], scroll=ft.ScrollMode.ALWAYS)], scroll=ft.ScrollMode.AUTO, expand=True)
            ],
            expand=True
        )
        
        if self.page and update_view:
            self.page.update()

    def _load_branch_view(self, update_view=True, search_term=""):
        print("Loading Branch View...")
        try:
            if search_term:
                branches = self.controller.search_branches(search_term)
            else:
                branches = self.controller.get_all_branches()
            print(f"Fetched {len(branches)} branches")
        except Exception as e:
            print(f"Error fetching branches: {e}")
            branches = []
        
        search_field = ft.TextField(
            hint_text="Search branches...",
            prefix_icon=ft.Icons.SEARCH,
            on_submit=lambda e: self._load_branch_view(search_term=e.control.value),
            width=300,
            border_radius=20,
            content_padding=10,
            value=search_term
        )

        data_table = ft.DataTable(
            
            border=ft.border.all(1, ft.Colors.GREY_300),
            border_radius=10,
            vertical_lines=ft.border.BorderSide(1, ft.Colors.GREY_200),
            horizontal_lines=ft.border.BorderSide(1, ft.Colors.GREY_200),
            heading_row_color=ft.Colors.BLUE_50,
            columns=[
                ft.DataColumn(ft.Text("ID")),
                ft.DataColumn(ft.Text("Name")),
                ft.DataColumn(ft.Text("City")),
                ft.DataColumn(ft.Text("Contact")),
                ft.DataColumn(ft.Text("Email")),
                ft.DataColumn(ft.Text("Hours")),
                ft.DataColumn(ft.Text("Actions")),
            ],
            rows=[
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(b['branch_id']))),
                        ft.DataCell(ft.Text(b['name'])),
                        ft.DataCell(ft.Text(b['city'])),
                        ft.DataCell(ft.Text(b['contact_no'] or "-")),
                        ft.DataCell(ft.Text(b['email'] or "-")),
                        ft.DataCell(ft.Text(b['operating_hours'] or "-")),
                        ft.DataCell(ft.Row([
                            ft.IconButton(ft.Icons.EDIT, icon_color=ft.Colors.BLUE, tooltip="Edit Branch",
                                        on_click=lambda e, b=b: self._show_branch_form(b)),
                            ft.IconButton(ft.Icons.DELETE, icon_color=ft.Colors.RED, tooltip="Delete Branch", 
                                        on_click=lambda e, id=b['branch_id']: self._delete_branch(id))
                        ])),
                    ]
                ) for b in branches
            ],
        )

        self.content_area.content = ft.Column(
            controls=[
                ft.Row([
                    ft.Text("Branch Management", size=28, weight=ft.FontWeight.BOLD),
                    ft.Row([
                        search_field,
                        ft.ElevatedButton("Add Branch", icon=ft.Icons.ADD, on_click=lambda e: self._show_branch_form(None))
                    ])
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Divider(),
                ft.Column([ft.Row([data_table], scroll=ft.ScrollMode.ALWAYS)], scroll=ft.ScrollMode.AUTO, expand=True)
            ],
            expand=True
        )
        
        if self.page and update_view:
            self.page.update()

    def _delete_branch(self, branch_id):
        if self.controller.delete_branch(branch_id):
            self.page.open(ft.SnackBar(ft.Text("Branch deleted successfully")))
            self._load_branch_view()
        else:
            self.page.open(ft.SnackBar(ft.Text("Error deleting branch")))
            self.page.update()

    def _delete_staff(self, staff_id):
        if self.controller.delete_staff(staff_id):
            self.page.open(ft.SnackBar(ft.Text("Staff deleted successfully")))
            self._load_staff_view()
        else:
            self.page.open(ft.SnackBar(ft.Text("Error deleting staff")))
            self.page.update()

    def _show_success_dialog(self, message, on_dismiss=None):
        def close_dialog(e):
            self.page.close(dialog)
            if on_dismiss:
                on_dismiss()

        lottie_base64 = self._load_lottie("tick.json")
        
        dialog = ft.AlertDialog(
            content=ft.Container(
                content=ft.Column([
                    ft.Lottie(src_base64=lottie_base64, width=150, height=150, repeat=False) if lottie_base64 else ft.Icon(ft.Icons.CHECK_CIRCLE, size=100, color=ft.Colors.GREEN),
                    ft.Text(message, size=20, weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER),
                    ft.ElevatedButton("OK", on_click=close_dialog, width=100)
                ], tight=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=20),
                padding=20,
                width=300,
                height=300,
                alignment=ft.alignment.center
            ),
            modal=True,
        )
        self.page.open(dialog)

    def _show_staff_form(self, staff=None):
        is_edit = staff is not None
        title = "Edit Staff Member" if is_edit else "Add New Staff Member"

        branches = self.controller.get_all_branches()
        branch_options = [ft.dropdown.Option(key=str(b['branch_id']), text=b['name']) for b in branches]

        # Form Fields with consistent styling
        def create_field(label, icon, control_type=ft.TextField, col=None, **kwargs):
            field = control_type(
                label=label,
                width=float('inf'),
                border=ft.InputBorder.OUTLINE,
                border_radius=8,
                bgcolor=ft.Colors.GREY_50,
                prefix_icon=icon,
                text_size=14,
                label_style=ft.TextStyle(size=14, color=ft.Colors.GREY_700),
                focused_border_color=ft.Colors.BLUE_600,
                **kwargs
            )
            if col:
                field.col = col
            return field

        name_field = create_field("Full Name", ft.Icons.PERSON, col=12, value=staff['name'] if is_edit else "")
        role_field = create_field("Role", ft.Icons.WORK, ft.Dropdown, col=12, options=[
            ft.dropdown.Option("Trainer"),
            ft.dropdown.Option("Receptionist"),
            ft.dropdown.Option("Manager"),
            ft.dropdown.Option("Cleaner")
        ], value=staff['role'] if is_edit else None)
        
        branch_val = str(staff['branch_id']) if is_edit and staff['branch_id'] else None
        branch_field = create_field("Branch", ft.Icons.BUSINESS, ft.Dropdown, col=12, options=branch_options, value=branch_val)
        
        phone_field = create_field("Phone Number", ft.Icons.PHONE, col=12, value=staff['phone'] if is_edit else "")
        email_field = create_field("Email Address", ft.Icons.EMAIL, col=12, value=staff['email'] if is_edit else "")
        salary_field = create_field("Salary", ft.Icons.ATTACH_MONEY, col=12, keyboard_type=ft.KeyboardType.NUMBER, value=str(staff['salary']) if is_edit else "")

        def save_staff(e):
            # Validation
            errors = False
            fields = [name_field, role_field, branch_field, phone_field, email_field, salary_field]
            for field in fields:
                if not field.value:
                    field.error_text = f"{field.label} is required"
                    errors = True
                else:
                    field.error_text = None
            
            # Email Validation
            if email_field.value and not re.match(r"[^@]+@[^@]+\.[^@]+", email_field.value):
                email_field.error_text = "Invalid email format"
                errors = True
            
            # Phone Validation
            if phone_field.value:
                if not re.match(r"^\+?[\d\s-]{8,20}$", phone_field.value):
                    phone_field.error_text = "Invalid phone number (8-20 digits/chars)"
                    errors = True
            
            # Salary Validation
            if salary_field.value:
                try:
                    salary = float(salary_field.value)
                    if salary <= 0:
                        salary_field.error_text = "Salary must be positive"
                        errors = True
                except ValueError:
                    salary_field.error_text = "Invalid salary amount"
                    errors = True

            self.page.update()
            
            if errors:
                return

            try:
                if is_edit:
                    self.controller.update_staff(
                        staff_id=staff['staff_id'],
                        branch_id=int(branch_field.value),
                        name=name_field.value,
                        role=role_field.value,
                        phone=phone_field.value,
                        email=email_field.value,
                        salary=float(salary_field.value),
                        hire_date=staff['hire_date'] # Keep original hire date
                    )
                    self._show_success_dialog("Staff Member Updated!", on_dismiss=self._load_staff_view)
                else:
                    self.controller.create_staff(
                        int(branch_field.value),
                        name_field.value,
                        role_field.value,
                        phone_field.value,
                        email_field.value,
                        float(salary_field.value),
                        datetime.date.today()
                    )
                    self._show_success_dialog("Staff Member Added!", on_dismiss=self._load_staff_view)
            except Exception as ex:
                self.page.open(ft.SnackBar(ft.Text(f"Error: {str(ex)}"), bgcolor=ft.Colors.RED))

        form_content = ft.Container(
            padding=20,
            bgcolor=ft.Colors.WHITE,
            border_radius=15,
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=15,
                color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK),
                offset=ft.Offset(0, 4)
            ),
            # width=None, # Removed constraints to avoid TypeError
            content=ft.Column([
                ft.Row([
                    ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: self._load_staff_view(), icon_color=ft.Colors.BLUE_900),
                    ft.Text(title, size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900)
                ]),
                ft.Divider(height=30, color=ft.Colors.TRANSPARENT),
                
                ft.Text("Personal Information", size=16, weight=ft.FontWeight.W_600, color=ft.Colors.GREY_700),
                ft.Column([
                    name_field,
                    phone_field,
                    email_field,
                ], spacing=20),
                
                ft.Divider(height=30, color=ft.Colors.GREY_100),
                
                ft.Text("Employment Details", size=16, weight=ft.FontWeight.W_600, color=ft.Colors.GREY_700),
                ft.Column([
                    role_field,
                    branch_field,
                    salary_field,
                ], spacing=20),

                ft.Divider(height=40, color=ft.Colors.TRANSPARENT),
                ft.Row([
                    ft.ElevatedButton(
                        "Save Staff Member", 
                        icon=ft.Icons.SAVE, 
                        style=ft.ButtonStyle(
                            bgcolor=ft.Colors.BLUE_600,
                            color=ft.Colors.WHITE,
                            padding=20,
                            shape=ft.RoundedRectangleBorder(radius=8),
                            elevation=2
                        ),
                        on_click=save_staff,
                        width=200
                    )
                ], alignment=ft.MainAxisAlignment.END)
            ])
        )

        self.content_area.content = ft.Container(
            content=form_content,
            alignment=ft.alignment.top_center,
            padding=20
        )
        self.page.update()

    def _show_branch_form(self, branch=None):
        is_edit = branch is not None
        title = "Edit Branch" if is_edit else "Add New Branch"

        # Form Fields with consistent styling
        def create_field(label, icon, control_type=ft.TextField, col=None, **kwargs):
            field = control_type(
                label=label,
                width=float('inf'),
                border=ft.InputBorder.OUTLINE,
                border_radius=8,
                bgcolor=ft.Colors.GREY_50,
                prefix_icon=icon,
                text_size=14,
                label_style=ft.TextStyle(size=14, color=ft.Colors.GREY_700),
                focused_border_color=ft.Colors.BLUE_600,
                **kwargs
            )
            if col:
                field.col = col
            return field

        name_field = create_field("Branch Name", ft.Icons.BUSINESS, col=12, value=branch['name'] if is_edit else "")
        city_field = create_field("City", ft.Icons.LOCATION_CITY, col=12, value=branch['city'] if is_edit else "")
        contact_field = create_field("Contact Number", ft.Icons.PHONE, col=12, value=branch['contact_no'] if is_edit else "")
        email_field = create_field("Email", ft.Icons.EMAIL, col=12, value=branch['email'] if is_edit else "")
        postal_code_field = create_field("Postal Code", ft.Icons.MARKUNREAD_MAILBOX, col=12, value=branch['postal_code'] if is_edit else "")
        hours_field = create_field("Operating Hours", ft.Icons.ACCESS_TIME, col=12, value=branch['operating_hours'] if is_edit else "")
        address_field = create_field("Address", ft.Icons.HOME, col={"sm": 12}, multiline=True, min_lines=2, value=branch['address'] if is_edit else "")
        
        def save_branch(e):
            errors = False
            fields = [name_field, city_field, contact_field]
            for field in fields:
                if not field.value:
                    field.error_text = f"{field.label} is required"
                    errors = True
                else:
                    field.error_text = None

            # Contact Validation
            if contact_field.value:
                if not re.match(r"^\+?[\d\s-]{8,20}$", contact_field.value):
                    contact_field.error_text = "Invalid contact number"
                    errors = True

            self.page.update()
            if errors: return

            try:
                if is_edit:
                    self.controller.update_branch(
                        branch_id=branch['branch_id'],
                        name=name_field.value,
                        city=city_field.value,
                        address=address_field.value,
                        postal_code=postal_code_field.value,
                        contact_no=contact_field.value,
                        email=email_field.value,
                        operating_hours=hours_field.value
                    )
                    self._show_success_dialog("Branch Updated Successfully!", on_dismiss=self._load_branch_view)
                else:
                    self.controller.create_branch(
                        name=name_field.value,
                        city=city_field.value,
                        address=address_field.value,
                        postal_code=postal_code_field.value,
                        contact_no=contact_field.value,
                        email=email_field.value,
                        operating_hours=hours_field.value
                    )
                    self._show_success_dialog("Branch Added Successfully!", on_dismiss=self._load_branch_view)
            except Exception as ex:
                self.page.open(ft.SnackBar(ft.Text(f"Error: {str(ex)}"), bgcolor=ft.Colors.RED))

        form_content = ft.Container(
            padding=20,
            bgcolor=ft.Colors.WHITE,
            border_radius=15,
            shadow=ft.BoxShadow(
                spread_radius=1,
                blur_radius=15,
                color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK),
                offset=ft.Offset(0, 4)
            ),
            width=None,
            # constraints=ft.BoxConstraints(max_width=800), # Removed constraints
            content=ft.Column([
                ft.Row([
                    ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: self._load_branch_view(), icon_color=ft.Colors.BLUE_900),
                    ft.Text(title, size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900)
                ]),
                ft.Divider(height=30, color=ft.Colors.TRANSPARENT),
                
                ft.Text("Branch Details", size=16, weight=ft.FontWeight.W_600, color=ft.Colors.GREY_700),
                ft.Column([
                    name_field,
                    city_field,
                    contact_field,
                    email_field,
                    postal_code_field,
                    hours_field,
                    address_field,
                ], spacing=20),

                ft.Divider(height=40, color=ft.Colors.TRANSPARENT),
                ft.Row([
                    ft.ElevatedButton(
                        "Save Branch", 
                        icon=ft.Icons.SAVE, 
                        style=ft.ButtonStyle(
                            bgcolor=ft.Colors.BLUE_600,
                            color=ft.Colors.WHITE,
                            padding=20,
                            shape=ft.RoundedRectangleBorder(radius=8),
                            elevation=2
                        ),
                        on_click=save_branch,
                        width=200
                    )
                ], alignment=ft.MainAxisAlignment.END)
            ])
        )

        self.content_area.content = ft.Container(
            content=form_content,
            alignment=ft.alignment.top_center,
            padding=20
        )
        self.page.update()

    def _load_member_view(self, update_view=True, search_term=""):
        print("Loading Member View...")
        try:
            if search_term:
                members = self.controller.search_members(search_term)
            else:
                members = self.controller.get_all_members()
        except Exception as e:
            print(f"Error fetching members: {e}")
            members = []
        
        search_field = ft.TextField(
            hint_text="Search members...",
            prefix_icon=ft.Icons.SEARCH,
            on_submit=lambda e: self._load_member_view(search_term=e.control.value),
            width=300,
            border_radius=20,
            content_padding=10,
            value=search_term
        )

        data_table = ft.DataTable(
            
            border=ft.border.all(1, ft.Colors.GREY_300),
            border_radius=10,
            vertical_lines=ft.border.BorderSide(1, ft.Colors.GREY_200),
            horizontal_lines=ft.border.BorderSide(1, ft.Colors.GREY_200),
            heading_row_color=ft.Colors.BLUE_50,
            columns=[
                ft.DataColumn(ft.Text("ID")),
                ft.DataColumn(ft.Text("Name")),
                ft.DataColumn(ft.Text("Plan")),
                ft.DataColumn(ft.Text("Discount")),
                ft.DataColumn(ft.Text("Paid Amount")),
                ft.DataColumn(ft.Text("Phone")),
                ft.DataColumn(ft.Text("Branch")),
                ft.DataColumn(ft.Text("Status")),
                ft.DataColumn(ft.Text("Actions")),
            ],
            rows=[
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(m['member_id']))),
                        ft.DataCell(ft.Text(m['name'])),
                        ft.DataCell(ft.Text(m['plan_name'] or "-")),
                        ft.DataCell(ft.Text(f"{m['discount']}%" if m['discount'] else "0%")),
                        ft.DataCell(ft.Text(f"${m.get('paid_amount', 0):.2f}")),
                        ft.DataCell(ft.Text(m['phone'] or "-")),
                        ft.DataCell(ft.Text(m['branch_name'] or "-")),
                        ft.DataCell(ft.Container(
                            content=ft.Text(m['status'], color=ft.Colors.WHITE, size=12),
                            bgcolor=ft.Colors.GREEN_400 if m['status'] == 'Active' else ft.Colors.RED_400,
                            padding=ft.padding.symmetric(horizontal=8, vertical=4),
                            border_radius=12
                        )),
                        ft.DataCell(ft.Row([
                            ft.IconButton(ft.Icons.CARD_MEMBERSHIP, icon_color=ft.Colors.ORANGE, tooltip="Manage Subscriptions",
                                        on_click=lambda e, m=m: self._show_subscription_dialog(m)),
                            ft.IconButton(ft.Icons.EDIT, icon_color=ft.Colors.BLUE, tooltip="Edit Member",
                                        on_click=lambda e, m=m: self._show_member_form(m)),
                            ft.IconButton(ft.Icons.DELETE, icon_color=ft.Colors.RED, tooltip="Delete Member", 
                                        on_click=lambda e, mid=m['member_id']: self._delete_member(mid))
                        ])),
                    ]
                ) for m in members
            ],
        )

        self.content_area.content = ft.Column(
            controls=[
                ft.Row([
                    ft.Text("Member Management", size=28, weight=ft.FontWeight.BOLD),
                    ft.Row([
                        search_field,
                        ft.ElevatedButton("Add Member", icon=ft.Icons.ADD, on_click=lambda e: self._show_member_form(None))
                    ])
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Divider(),
                ft.Column([ft.Row([data_table], scroll=ft.ScrollMode.ALWAYS)], scroll=ft.ScrollMode.AUTO, expand=True)
            ],
            expand=True
        )
        
        if self.page and update_view:
            self.page.update()

    def _delete_member(self, member_id):
        if self.controller.delete_member(member_id):
            self.page.open(ft.SnackBar(ft.Text("Member deleted successfully")))
            self._load_member_view()
        else:
            self.page.open(ft.SnackBar(ft.Text("Error deleting member")))
            self.page.update()

    def _show_member_form(self, member=None):
        is_edit = member is not None
        title = "Edit Member" if is_edit else "Add New Member"
        
        branches = self.controller.get_all_branches()
        branch_options = [ft.dropdown.Option(key=str(b['branch_id']), text=b['name']) for b in branches]

        plans = self.controller.get_all_plans()
        plan_options = [ft.dropdown.Option(key=str(p['plan_id']), text=p['name']) for p in plans]

        def create_field(label, icon, control_type=ft.TextField, col=None, **kwargs):
            field = control_type(
                label=label,
                width=float('inf'),
                border=ft.InputBorder.OUTLINE,
                border_radius=8,
                bgcolor=ft.Colors.GREY_50,
                prefix_icon=icon,
                text_size=14,
                label_style=ft.TextStyle(size=14, color=ft.Colors.GREY_700),
                focused_border_color=ft.Colors.BLUE_600,
                **kwargs
            )
            if col:
                field.col = col
            return field

        name_field = create_field("Full Name", ft.Icons.PERSON, col=12, value=member['name'] if is_edit else "")
        gender_field = create_field("Gender", ft.Icons.PERSON_OUTLINE, ft.Dropdown, col=12, options=[
            ft.dropdown.Option("Male"),
            ft.dropdown.Option("Female"),
            ft.dropdown.Option("Other")
        ], value=member['gender'] if is_edit else None)
        
        branch_val = str(member['branch_id']) if is_edit and member['branch_id'] else None
        branch_field = create_field("Branch", ft.Icons.BUSINESS, ft.Dropdown, col=12, options=branch_options, value=branch_val)
        
        plan_val = str(member['membership_plan_id']) if is_edit and member['membership_plan_id'] else None
        plan_field = create_field("Membership Plan", ft.Icons.LOYALTY, ft.Dropdown, col=12, options=plan_options, value=plan_val)

        discount_field = create_field("Discount (%)", ft.Icons.PERCENT, col=12, keyboard_type=ft.KeyboardType.NUMBER, value=str(member['discount']) if is_edit and member['discount'] else "0")

        phone_field = create_field("Phone Number", ft.Icons.PHONE, col=12, value=member['phone'] if is_edit else "")
        email_field = create_field("Email Address", ft.Icons.EMAIL, col=12, value=member['email'] if is_edit else "")
        address_field = create_field("Address", ft.Icons.HOME, col={"sm": 12}, multiline=True, min_lines=2, value=member['address'] if is_edit else "")
        status_field = create_field("Status", ft.Icons.INFO, ft.Dropdown, col=12, options=[
            ft.dropdown.Option("Active"),
            ft.dropdown.Option("Inactive")
        ], value=member['status'] if is_edit else "Active")

        def save_member(e):
            errors = False
            fields = [name_field, branch_field, phone_field, email_field]
            for field in fields:
                if not field.value:
                    field.error_text = f"{field.label} is required"
                    errors = True
                else:
                    field.error_text = None
            
            if email_field.value and not re.match(r"[^@]+@[^@]+\.[^@]+", email_field.value):
                email_field.error_text = "Invalid email format"
                errors = True
            
            if phone_field.value and not re.match(r"^\+?[\d\s-]{8,20}$", phone_field.value):
                phone_field.error_text = "Invalid phone number"
                errors = True

            if discount_field.value:
                try:
                    d = float(discount_field.value)
                    if d < 0 or d > 100:
                        discount_field.error_text = "0-100"
                        errors = True
                except:
                    discount_field.error_text = "Invalid number"
                    errors = True

            if errors:
                self.page.update()
                return

            try:
                if is_edit:
                    self.controller.update_member(
                        member_id=member['member_id'],
                        branch_id=branch_field.value,
                        membership_plan_id=plan_field.value,
                        name=name_field.value,
                        gender=gender_field.value,
                        phone=phone_field.value,
                        email=email_field.value,
                        address=address_field.value,
                        status=status_field.value,
                        discount=float(discount_field.value) if discount_field.value else 0
                    )
                    self._show_success_dialog("Member updated successfully!", on_dismiss=lambda: self._load_member_view())
                else:
                    self.controller.create_member(
                        branch_id=branch_field.value,
                        membership_plan_id=plan_field.value,
                        name=name_field.value,
                        gender=gender_field.value,
                        phone=phone_field.value,
                        email=email_field.value,
                        address=address_field.value,
                        status=status_field.value,
                        discount=float(discount_field.value) if discount_field.value else 0
                    )
                    self._show_success_dialog("Member added successfully!", on_dismiss=lambda: self._load_member_view())
            except Exception as ex:
                self.page.open(ft.SnackBar(ft.Text(f"Error: {str(ex)}"), bgcolor=ft.Colors.RED))
                self.page.update()

        form_content = ft.Container(
            width=None,
            # constraints=ft.BoxConstraints(max_width=800), # Removed constraints
            bgcolor=ft.Colors.WHITE,
            padding=20,
            border_radius=15,
            shadow=ft.BoxShadow(blur_radius=10, color=ft.Colors.BLACK12),
            content=ft.Column([
                ft.Row([
                    ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: self._load_member_view(), icon_color=ft.Colors.BLUE_900),
                    ft.Text(title, size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900)
                ]),
                ft.Divider(height=30, color=ft.Colors.TRANSPARENT),
                
                ft.Text("Member Details", size=16, weight=ft.FontWeight.W_600, color=ft.Colors.GREY_700),
                ft.Column([
                    name_field,
                    gender_field,
                    branch_field,
                    plan_field,
                    discount_field,
                    status_field,
                    phone_field,
                    email_field,
                    address_field,
                ], spacing=20),

                ft.Divider(height=40, color=ft.Colors.TRANSPARENT),
                ft.Row([
                    ft.ElevatedButton(
                        "Save Member", 
                        icon=ft.Icons.SAVE, 
                        style=ft.ButtonStyle(
                            bgcolor=ft.Colors.BLUE_600,
                            color=ft.Colors.WHITE,
                            padding=20,
                            shape=ft.RoundedRectangleBorder(radius=8),
                            elevation=2
                        ),
                        on_click=save_member,
                        width=200
                    )
                ], alignment=ft.MainAxisAlignment.END)
            ])
        )

        self.content_area.content = ft.Container(
            content=form_content,
            alignment=ft.alignment.top_center,
            padding=20
        )
        self.page.update()

    def _load_equipment_view(self, update_view=True, search_term=""):
        print("Loading Equipment View...")
        try:
            if search_term:
                equipment = self.controller.search_equipment(search_term)
            else:
                equipment = self.controller.get_all_equipment()
        except Exception as e:
            print(f"Error fetching equipment: {e}")
            equipment = []
        
        search_field = ft.TextField(
            hint_text="Search equipment...",
            prefix_icon=ft.Icons.SEARCH,
            on_submit=lambda e: self._load_equipment_view(search_term=e.control.value),
            width=300,
            border_radius=20,
            content_padding=10,
            value=search_term
        )

        data_table = ft.DataTable(
            
            border=ft.border.all(1, ft.Colors.GREY_300),
            border_radius=10,
            vertical_lines=ft.border.BorderSide(1, ft.Colors.GREY_200),
            horizontal_lines=ft.border.BorderSide(1, ft.Colors.GREY_200),
            heading_row_color=ft.Colors.BLUE_50,
            columns=[
                ft.DataColumn(ft.Text("ID")),
                ft.DataColumn(ft.Text("Name")),
                ft.DataColumn(ft.Text("Branch")),
                ft.DataColumn(ft.Text("Manufacturer")),
                ft.DataColumn(ft.Text("Model")),
                ft.DataColumn(ft.Text("Condition")),
                ft.DataColumn(ft.Text("Actions")),
            ],
            rows=[
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(e['equipment_id']))),
                        ft.DataCell(ft.Text(e['name'])),
                        ft.DataCell(ft.Text(e['branch_name'] or "-")),
                        ft.DataCell(ft.Text(e['manufacturer'] or "-")),
                        ft.DataCell(ft.Text(e['model_no'] or "-")),
                        ft.DataCell(ft.Container(
                            content=ft.Text(e['condition'] or "-", color=ft.Colors.WHITE, size=12),
                            bgcolor=ft.Colors.GREEN_400 if e['condition'] == 'New' else (ft.Colors.ORANGE_400 if e['condition'] == 'Good' else ft.Colors.RED_400),
                            padding=ft.padding.symmetric(horizontal=8, vertical=4),
                            border_radius=12
                        )),
                        ft.DataCell(ft.Row([
                            ft.IconButton(ft.Icons.BUILD, icon_color=ft.Colors.ORANGE, tooltip="Maintenance Logs",
                                        on_click=lambda _, eq=e: self._show_maintenance_logs(eq)),
                            ft.IconButton(ft.Icons.EDIT, icon_color=ft.Colors.BLUE, tooltip="Edit Equipment",
                                        on_click=lambda _, eq=e: self._show_equipment_form(eq)),
                            ft.IconButton(ft.Icons.DELETE, icon_color=ft.Colors.RED, tooltip="Delete Equipment", 
                                        on_click=lambda _, eid=e['equipment_id']: self._delete_equipment(eid))
                        ])),
                    ]
                ) for e in equipment
            ],
        )

        self.content_area.content = ft.Column(
            controls=[
                ft.Row([
                    ft.Text("Equipment Management", size=28, weight=ft.FontWeight.BOLD),
                    ft.Row([
                        search_field,
                        ft.ElevatedButton("Add Equipment", icon=ft.Icons.ADD, on_click=lambda e: self._show_equipment_form(None))
                    ])
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Divider(),
                ft.Column([ft.Row([data_table], scroll=ft.ScrollMode.ALWAYS)], scroll=ft.ScrollMode.AUTO, expand=True)
            ],
            expand=True
        )
        
        if self.page and update_view:
            self.page.update()

    def _delete_equipment(self, equipment_id):
        if self.controller.delete_equipment(equipment_id):
            self.page.open(ft.SnackBar(ft.Text("Equipment deleted successfully")))
            self._load_equipment_view()
        else:
            self.page.open(ft.SnackBar(ft.Text("Error deleting equipment")))
            self.page.update()

    def _show_equipment_form(self, equipment=None):
        is_edit = equipment is not None
        title = "Edit Equipment" if is_edit else "Add New Equipment"
        
        branches = self.controller.get_all_branches()
        branch_options = [ft.dropdown.Option(key=str(b['branch_id']), text=b['name']) for b in branches]

        def create_field(label, icon, control_type=ft.TextField, col=None, **kwargs):
            field = control_type(
                label=label,
                width=float('inf'),
                border=ft.InputBorder.OUTLINE,
                border_radius=8,
                bgcolor=ft.Colors.GREY_50,
                prefix_icon=icon,
                text_size=14,
                label_style=ft.TextStyle(size=14, color=ft.Colors.GREY_700),
                focused_border_color=ft.Colors.BLUE_600,
                **kwargs
            )
            if col:
                field.col = col
            return field

        name_field = create_field("Equipment Name", ft.Icons.FITNESS_CENTER, col=12, value=equipment['name'] if is_edit else "")
        branch_field = create_field("Branch", ft.Icons.BUSINESS, ft.Dropdown, col=12, options=branch_options, value=str(equipment['branch_id']) if is_edit and equipment['branch_id'] else None)
        manufacturer_field = create_field("Manufacturer", ft.Icons.BUILD, col=12, value=equipment['manufacturer'] if is_edit else "")
        model_field = create_field("Model No", ft.Icons.NUMBERS, col=12, value=equipment['model_no'] if is_edit else "")
        condition_field = create_field("Condition", ft.Icons.INFO, ft.Dropdown, col=12, options=[
            ft.dropdown.Option("New"),
            ft.dropdown.Option("Good"),
            ft.dropdown.Option("Fair"),
            ft.dropdown.Option("Poor")
        ], value=equipment['condition'] if is_edit else "New")
        
        def create_date_picker_field(label, icon, col=None, initial_value=None):
            date_value = None
            if initial_value:
                if isinstance(initial_value, str):
                    try:
                        date_value = datetime.datetime.strptime(initial_value, "%Y-%m-%d")
                    except:
                        pass
                elif isinstance(initial_value, (datetime.date, datetime.datetime)):
                    date_value = initial_value

            field = ft.TextField(
                label=label,
                value=str(initial_value) if initial_value else "",
                read_only=True,
                border=ft.InputBorder.OUTLINE,
                border_radius=8,
                bgcolor=ft.Colors.GREY_50,
                prefix_icon=icon,
                text_size=14,
                label_style=ft.TextStyle(size=14, color=ft.Colors.GREY_700),
                focused_border_color=ft.Colors.BLUE_600,
            )
            if col:
                field.col = col

            def on_date_change(e):
                if e.control.value:
                    field.value = e.control.value.strftime("%Y-%m-%d")
                    field.update()

            date_picker = ft.DatePicker(
                on_change=on_date_change,
                first_date=datetime.datetime(2000, 1, 1),
                last_date=datetime.datetime(2050, 12, 31),
                value=date_value
            )
            
            field.suffix = ft.IconButton(
                ft.Icons.CALENDAR_MONTH,
                on_click=lambda _: self.page.open(date_picker)
            )
            
            return field

        # Date fields
        purchase_date_val = equipment['purchase_date'] if is_edit and equipment['purchase_date'] else datetime.date.today()
        purchase_date_field = create_date_picker_field("Purchase Date", ft.Icons.CALENDAR_TODAY, col=12, initial_value=purchase_date_val)
        
        warranty_val = equipment['warranty_expiry'] if is_edit and equipment['warranty_expiry'] else None
        warranty_field = create_date_picker_field("Warranty Expiry", ft.Icons.SECURITY, col=12, initial_value=warranty_val)

        def save_equipment(e):
            errors = False
            fields = [name_field, branch_field]
            for field in fields:
                if not field.value:
                    field.error_text = f"{field.label} is required"
                    errors = True
                else:
                    field.error_text = None
            
            if errors:
                self.page.update()
                return

            try:
                if is_edit:
                    self.controller.update_equipment(
                        equipment_id=equipment['equipment_id'],
                        branch_id=branch_field.value,
                        name=name_field.value,
                        manufacturer=manufacturer_field.value,
                        model_no=model_field.value,
                        purchase_date=purchase_date_field.value,
                        warranty_expiry=warranty_field.value,
                        condition=condition_field.value,
                        last_service_date=None # Optional for now
                    )
                    self._show_success_dialog("Equipment updated successfully!", on_dismiss=lambda: self._load_equipment_view())
                else:
                    self.controller.create_equipment(
                        branch_id=branch_field.value,
                        name=name_field.value,
                        manufacturer=manufacturer_field.value,
                        model_no=model_field.value,
                        purchase_date=purchase_date_field.value,
                        warranty_expiry=warranty_field.value,
                        condition=condition_field.value,
                        last_service_date=None
                    )
                    self._show_success_dialog("Equipment added successfully!", on_dismiss=lambda: self._load_equipment_view())
            except Exception as ex:
                self.page.open(ft.SnackBar(ft.Text(f"Error: {str(ex)}"), bgcolor=ft.Colors.RED))
                self.page.update()

        form_content = ft.Container(
            width=None,
            # constraints=ft.BoxConstraints(max_width=800), # Removed constraints
            bgcolor=ft.Colors.WHITE,
            padding=20,
            border_radius=15,
            shadow=ft.BoxShadow(blur_radius=10, color=ft.Colors.BLACK12),
            content=ft.Column([
                ft.Row([
                    ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: self._load_equipment_view(), icon_color=ft.Colors.BLUE_900),
                    ft.Text(title, size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900)
                ]),
                ft.Divider(height=30, color=ft.Colors.TRANSPARENT),
                
                ft.Text("Equipment Details", size=16, weight=ft.FontWeight.W_600, color=ft.Colors.GREY_700),
                ft.Column([
                    name_field,
                    branch_field,
                    manufacturer_field,
                    model_field,
                    condition_field,
                    purchase_date_field,
                    warranty_field,
                ], spacing=20),

                ft.Divider(height=40, color=ft.Colors.TRANSPARENT),
                ft.Row([
                    ft.ElevatedButton(
                        "Save Equipment", 
                        icon=ft.Icons.SAVE, 
                        style=ft.ButtonStyle(
                            bgcolor=ft.Colors.BLUE_600,
                            color=ft.Colors.WHITE,
                            padding=20,
                            shape=ft.RoundedRectangleBorder(radius=8),
                            elevation=2
                        ),
                        on_click=save_equipment,
                        width=200
                    )
                ], alignment=ft.MainAxisAlignment.END)
            ])
        )

        self.content_area.content = ft.Container(
            content=form_content,
            alignment=ft.alignment.top_center,
            padding=20
        )
        self.page.update()

    def _load_membership_plan_view(self, update_view=True, search_term=""):
        print("Loading Membership Plan View...")
        try:
            if search_term:
                plans = self.controller.search_plans(search_term)
            else:
                plans = self.controller.get_all_plans()
        except Exception as e:
            print(f"Error fetching membership plans: {e}")
            plans = []
        
        search_field = ft.TextField(
            hint_text="Search plans...",
            prefix_icon=ft.Icons.SEARCH,
            on_submit=lambda e: self._load_membership_plan_view(search_term=e.control.value),
            width=300,
            border_radius=20,
            content_padding=10,
            value=search_term
        )

        data_table = ft.DataTable(
            
            border=ft.border.all(1, ft.Colors.GREY_300),
            border_radius=10,
            vertical_lines=ft.border.BorderSide(1, ft.Colors.GREY_200),
            horizontal_lines=ft.border.BorderSide(1, ft.Colors.GREY_200),
            heading_row_color=ft.Colors.BLUE_50,
            columns=[
                ft.DataColumn(ft.Text("ID")),
                ft.DataColumn(ft.Text("Name")),
                ft.DataColumn(ft.Text("Duration (Months)")),
                ft.DataColumn(ft.Text("Fee")),
                ft.DataColumn(ft.Text("Signup Fee")),
                ft.DataColumn(ft.Text("Status")),
                ft.DataColumn(ft.Text("Actions")),
            ],
            rows=[
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(p['plan_id']))),
                        ft.DataCell(ft.Text(p['name'])),
                        ft.DataCell(ft.Text(str(p['duration_months']))),
                        ft.DataCell(ft.Text(f"${p['fee']}")),
                        ft.DataCell(ft.Text(f"${p['signup_fee']}")),
                        ft.DataCell(ft.Container(
                            content=ft.Text("Active" if p['is_active'] else "Inactive", color=ft.Colors.WHITE, size=12),
                            bgcolor=ft.Colors.GREEN_400 if p['is_active'] else ft.Colors.GREY_400,
                            padding=ft.padding.symmetric(horizontal=8, vertical=4),
                            border_radius=12
                        )),
                        ft.DataCell(ft.Row([
                            ft.IconButton(ft.Icons.EDIT, icon_color=ft.Colors.BLUE, tooltip="Edit Plan",
                                        on_click=lambda _, pl=p: self._show_membership_plan_form(pl)),
                            ft.IconButton(ft.Icons.DELETE, icon_color=ft.Colors.RED, tooltip="Delete Plan", 
                                        on_click=lambda _, pid=p['plan_id']: self._delete_membership_plan(pid))
                        ])),
                    ]
                ) for p in plans
            ],
        )

        self.content_area.content = ft.Column(
            controls=[
                ft.Row([
                    ft.Text("Membership Plans", size=28, weight=ft.FontWeight.BOLD),
                    ft.Row([
                        search_field,
                        ft.ElevatedButton("Add Plan", icon=ft.Icons.ADD, on_click=lambda e: self._show_membership_plan_form(None))
                    ])
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Divider(),
                ft.Column([ft.Row([data_table], scroll=ft.ScrollMode.ALWAYS)], scroll=ft.ScrollMode.AUTO, expand=True)
            ],
            expand=True
        )
        
        if self.page and update_view:
            self.page.update()

    def _delete_membership_plan(self, plan_id):
        if self.controller.delete_plan(plan_id):
            self.page.open(ft.SnackBar(ft.Text("Membership Plan deleted successfully")))
            self._load_membership_plan_view()
        else:
            self.page.open(ft.SnackBar(ft.Text("Error deleting membership plan")))
            self.page.update()

    def _show_membership_plan_form(self, plan=None):
        is_edit = plan is not None
        title = "Edit Membership Plan" if is_edit else "Add New Membership Plan"
        
        def create_field(label, icon, control_type=ft.TextField, col=None, **kwargs):
            field = control_type(
                label=label,
                width=float('inf'),
                border=ft.InputBorder.OUTLINE,
                border_radius=8,
                bgcolor=ft.Colors.GREY_50,
                prefix_icon=icon,
                text_size=14,
                label_style=ft.TextStyle(size=14, color=ft.Colors.GREY_700),
                focused_border_color=ft.Colors.BLUE_600,
                **kwargs
            )
            if col:
                field.col = col
            return field

        name_field = create_field("Plan Name", ft.Icons.LABEL, col=12, value=plan['name'] if is_edit else "")
        duration_field = create_field("Duration (Months)", ft.Icons.TIMER, col=12, keyboard_type=ft.KeyboardType.NUMBER, value=str(plan['duration_months']) if is_edit else "")
        fee_field = create_field("Monthly Fee", ft.Icons.ATTACH_MONEY, col=12, keyboard_type=ft.KeyboardType.NUMBER, value=str(plan['fee']) if is_edit else "")
        signup_fee_field = create_field("Signup Fee", ft.Icons.MONEY, col=12, keyboard_type=ft.KeyboardType.NUMBER, value=str(plan['signup_fee']) if is_edit else "0")
        description_field = create_field("Description", ft.Icons.DESCRIPTION, col={"sm": 12}, multiline=True, min_lines=2, value=plan['description'] if is_edit else "")
        features_field = create_field("Features (comma separated)", ft.Icons.LIST, col={"sm": 12}, multiline=True, min_lines=2, value=plan['features'] if is_edit else "")
        is_active_field = ft.Switch(label="Active Plan", value=plan['is_active'] if is_edit else True)

        def save_plan(e):
            errors = False
            fields = [name_field, duration_field, fee_field]
            for field in fields:
                if not field.value:
                    field.error_text = f"{field.label} is required"
                    errors = True
                else:
                    field.error_text = None
            
            # Numeric validation
            try:
                if duration_field.value and int(duration_field.value) <= 0:
                    duration_field.error_text = "Must be positive"
                    errors = True
                if fee_field.value and float(fee_field.value) < 0:
                    fee_field.error_text = "Cannot be negative"
                    errors = True
                if signup_fee_field.value and float(signup_fee_field.value) < 0:
                    signup_fee_field.error_text = "Cannot be negative"
                    errors = True
            except ValueError:
                errors = True

            if errors:
                self.page.update()
                return

            try:
                if is_edit:
                    self.controller.update_plan(
                        plan_id=plan['plan_id'],
                        name=name_field.value,
                        duration_months=int(duration_field.value),
                        fee=float(fee_field.value),
                        signup_fee=float(signup_fee_field.value) if signup_fee_field.value else 0,
                        description=description_field.value,
                        features=features_field.value,
                        is_active=is_active_field.value
                    )
                    self._show_success_dialog("Membership Plan updated successfully!", on_dismiss=lambda: self._load_membership_plan_view())
                else:
                    self.controller.create_plan(
                        name=name_field.value,
                        duration_months=int(duration_field.value),
                        fee=float(fee_field.value),
                        signup_fee=float(signup_fee_field.value) if signup_fee_field.value else 0,
                        description=description_field.value,
                        features=features_field.value,
                        is_active=is_active_field.value
                    )
                    self._show_success_dialog("Membership Plan added successfully!", on_dismiss=lambda: self._load_membership_plan_view())
            except Exception as ex:
                self.page.open(ft.SnackBar(ft.Text(f"Error: {str(ex)}"), bgcolor=ft.Colors.RED))
                self.page.update()

        form_content = ft.Container(
            width=None,
            # constraints=ft.BoxConstraints(max_width=800), # Removed constraints
            bgcolor=ft.Colors.WHITE,
            padding=20,
            border_radius=15,
            shadow=ft.BoxShadow(blur_radius=10, color=ft.Colors.BLACK12),
            content=ft.Column([
                ft.Row([
                    ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda e: self._load_membership_plan_view(), icon_color=ft.Colors.BLUE_900),
                    ft.Text(title, size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900)
                ]),
                ft.Divider(height=30, color=ft.Colors.TRANSPARENT),
                
                ft.Text("Plan Details", size=16, weight=ft.FontWeight.W_600, color=ft.Colors.GREY_700),
                ft.Column([
                    name_field,
                    duration_field,
                    fee_field,
                    signup_fee_field,
                    description_field,
                    features_field,
                ], spacing=20),
                
                ft.Row([is_active_field]),

                ft.Divider(height=40, color=ft.Colors.TRANSPARENT),
                ft.Row([
                    ft.ElevatedButton(
                        "Save Plan", 
                        icon=ft.Icons.SAVE, 
                        style=ft.ButtonStyle(
                            bgcolor=ft.Colors.BLUE_600,
                            color=ft.Colors.WHITE,
                            padding=20,
                            shape=ft.RoundedRectangleBorder(radius=8),
                            elevation=2
                        ),
                        on_click=save_plan,
                        width=200
                    )
                ], alignment=ft.MainAxisAlignment.END)
            ])
        )

        self.content_area.content = ft.Container(
            content=form_content,
            alignment=ft.alignment.top_center,
            padding=20
        )
        self.page.update()

    def _show_subscription_dialog(self, member):
        subscriptions = self.controller.get_member_subscriptions(member['member_id'])
        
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
        if self.controller.delete_subscription(subscription_id):
            self.page.open(ft.SnackBar(ft.Text("Subscription deleted successfully")))
            # Refresh the dialog
            self.page.close(dialog) # Close current dialog
            self._show_subscription_dialog(member) # Reopen
        else:
            self.page.open(ft.SnackBar(ft.Text("Error deleting subscription")))
            self.page.update()

    def _show_edit_subscription_form(self, subscription, member, parent_dialog):
        self.page.close(parent_dialog)
        
        plans = self.controller.get_all_plans()
        plan_options = [ft.dropdown.Option(key=str(p['plan_id']), text=p['name']) for p in plans]
        
        plan_dropdown = ft.Dropdown(label="Plan", options=plan_options, value=str(subscription['plan_id']), width=float('inf'))
        
        # Date fields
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
            field.suffix = ft.IconButton(ft.Icons.CALENDAR_MONTH, on_click=lambda _: self.page.open(picker))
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
                self.controller.update_subscription(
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

    def _show_add_subscription_form(self, member):
        plans = self.controller.get_all_plans()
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
        
        start_date_field.suffix = ft.IconButton(
            ft.Icons.CALENDAR_MONTH,
            on_click=lambda _: self.page.open(date_picker)
        )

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
                    # Apply member discount if any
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
                self.controller.create_subscription(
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

    def _load_payment_view(self, update_view=True, search_term=""):
        print("Loading Payment View...")
        try:
            if search_term:
                payments = self.controller.search_payments(search_term)
            else:
                payments = self.controller.get_all_payments()
        except Exception as e:
            print(f"Error fetching payments: {e}")
            payments = []
        
        search_field = ft.TextField(
            hint_text="Search payments...",
            prefix_icon=ft.Icons.SEARCH,
            on_submit=lambda e: self._load_payment_view(search_term=e.control.value),
            width=300,
            border_radius=20,
            content_padding=10,
            value=search_term
        )

        data_table = ft.DataTable(
            border=ft.border.all(1, ft.Colors.GREY_300),
            border_radius=10,
            vertical_lines=ft.border.BorderSide(1, ft.Colors.GREY_200),
            horizontal_lines=ft.border.BorderSide(1, ft.Colors.GREY_200),
            heading_row_color=ft.Colors.BLUE_50,
            columns=[
                ft.DataColumn(ft.Text("ID")),
                ft.DataColumn(ft.Text("Member")),
                ft.DataColumn(ft.Text("Amount")),
                ft.DataColumn(ft.Text("Date")),
                ft.DataColumn(ft.Text("Method")),
                ft.DataColumn(ft.Text("Status")),
                ft.DataColumn(ft.Text("Transaction ID")),
                ft.DataColumn(ft.Text("Actions")),
            ],
            rows=[
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(p['payment_id']))),
                        ft.DataCell(ft.Text(p['member_name'])),
                        ft.DataCell(ft.Text(f"${p['amount']}")),
                        ft.DataCell(ft.Text(str(p['payment_date']))),
                        ft.DataCell(ft.Text(p['method'] or "-")),
                        ft.DataCell(ft.Container(
                            content=ft.Text(p['status'], color=ft.Colors.WHITE, size=12),
                            bgcolor=ft.Colors.GREEN_400 if p['status'] == 'Completed' else (ft.Colors.ORANGE_400 if p['status'] == 'Pending' else ft.Colors.RED_400),
                            padding=ft.padding.symmetric(horizontal=8, vertical=4),
                            border_radius=12
                        )),
                        ft.DataCell(ft.Text(p['transaction_id'] or "-")),
                        ft.DataCell(ft.Row([
                            ft.IconButton(ft.Icons.EDIT, icon_color=ft.Colors.BLUE, tooltip="Edit Payment",
                                        on_click=lambda _, pay=p: self._show_payment_form(pay)),
                            ft.IconButton(ft.Icons.DELETE, icon_color=ft.Colors.RED, tooltip="Delete Payment", 
                                        on_click=lambda _, pid=p['payment_id']: self._delete_payment(pid))
                        ])),
                    ]
                ) for p in payments
            ],
        )

        self.content_area.content = ft.Column(
            controls=[
                ft.Row([
                    ft.Text("Payment History", size=28, weight=ft.FontWeight.BOLD),
                    search_field
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Divider(),
                ft.Column([ft.Row([data_table], scroll=ft.ScrollMode.ALWAYS)], scroll=ft.ScrollMode.AUTO, expand=True)
            ],
            expand=True
        )
        
        if self.page and update_view:
            self.page.update()

    def _delete_payment(self, payment_id):
        if self.controller.delete_payment(payment_id):
            self.page.open(ft.SnackBar(ft.Text("Payment deleted successfully")))
            self._load_payment_view()
        else:
            self.page.open(ft.SnackBar(ft.Text("Error deleting payment")))
            self.page.update()

    def _show_payment_form(self, payment):
        # Only for editing existing payments
        
        amount_field = ft.TextField(label="Amount", value=str(payment['amount']), keyboard_type=ft.KeyboardType.NUMBER, width=float('inf'))
        method_field = ft.Dropdown(
            label="Payment Method", 
            options=[
                ft.dropdown.Option("Cash"),
                ft.dropdown.Option("Card"),
                ft.dropdown.Option("Transfer")
            ],
            value=payment['method'],
            width=float('inf')
        )
        status_field = ft.Dropdown(
            label="Status", 
            options=[
                ft.dropdown.Option("Completed"),
                ft.dropdown.Option("Pending"),
                ft.dropdown.Option("Failed"),
                ft.dropdown.Option("Refunded")
            ],
            value=payment['status'],
            width=float('inf')
        )
        transaction_id_field = ft.TextField(label="Transaction ID", value=payment['transaction_id'] or "", width=float('inf'), read_only=True)
        
        # Date field
        date_val = payment['payment_date']
        if isinstance(date_val, str):
             date_val = datetime.datetime.strptime(date_val, "%Y-%m-%d").date()
             
        date_field = ft.TextField(label="Payment Date", value=str(date_val), read_only=True, width=float('inf'))
        
        def on_date_change(e):
            if e.control.value:
                date_field.value = e.control.value.strftime("%Y-%m-%d")
                date_field.update()

        date_picker = ft.DatePicker(
            on_change=on_date_change,
            first_date=datetime.datetime(2000, 1, 1),
            last_date=datetime.datetime(2050, 12, 31),
            value=date_val
        )
        
        date_field.suffix = ft.IconButton(
            ft.Icons.CALENDAR_MONTH,
            on_click=lambda _: self.page.open(date_picker)
        )

        def save_payment(e):
            try:
                self.controller.update_payment(
                    payment_id=payment['payment_id'],
                    amount=float(amount_field.value),
                    payment_date=date_field.value,
                    method=method_field.value,
                    status=status_field.value,
                    transaction_id=transaction_id_field.value
                )
                self.page.close(dialog)
                self._show_success_dialog("Payment Updated!", on_dismiss=lambda: self._load_payment_view())
            except Exception as ex:
                self.page.open(ft.SnackBar(ft.Text(f"Error: {str(ex)}"), bgcolor=ft.Colors.RED))
                self.page.update()

        def close_dialog(e):
            self.page.close(dialog)

        dialog = ft.AlertDialog(
            title=ft.Text("Edit Payment"),
            content=ft.Column([
                amount_field,
                date_field,
                method_field,
                status_field,
                transaction_id_field
            ], tight=True, width=400),
            actions=[
                ft.ElevatedButton("Save", on_click=save_payment),
                ft.TextButton("Cancel", on_click=close_dialog)
            ]
        )
        self.page.open(dialog)

    def _load_class_view(self, update_view=True):
        self._cancel_refresh_timer()
        
        def search_classes(e):
            term = search_field.value
            if term:
                classes = self.controller.search_classes(term)
            else:
                classes = self.controller.get_all_classes()
            update_table(classes)

        search_field = ft.TextField(
            hint_text="Search classes...",
            prefix_icon=ft.Icons.SEARCH,
            on_submit=search_classes,
            width=300
        )

        def update_table(classes):
            data_table.rows = [
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(c['class_name'])),
                        ft.DataCell(ft.Text(c['branch_name'])),
                        ft.DataCell(ft.Column([
                            ft.Text(c['trainer_name'] or "No Trainer", weight=ft.FontWeight.BOLD),
                            ft.Text(c['trainer_role'] or "", size=10, color=ft.Colors.GREY)
                        ], spacing=0)),
                        ft.DataCell(ft.Text(str(c['start_time']))),
                        ft.DataCell(ft.Text(str(c['end_time']))),
                        ft.DataCell(ft.Text(str(c['capacity']))),
                        ft.DataCell(ft.Text(c['room_number'] or "-")),
                        ft.DataCell(ft.Row([
                            ft.IconButton(ft.Icons.EDIT, icon_color=ft.Colors.BLUE, tooltip="Edit Class",
                                        on_click=lambda _, cls=c: self._show_class_form(cls)),
                            ft.IconButton(ft.Icons.DELETE, icon_color=ft.Colors.RED, tooltip="Delete Class", 
                                        on_click=lambda _, cid=c['class_id']: self._delete_class(cid))
                        ])),
                    ]
                ) for c in classes
            ]
            if self.page:
                self.page.update()

        data_table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Class Name")),
                ft.DataColumn(ft.Text("Branch")),
                ft.DataColumn(ft.Text("Trainer")),
                ft.DataColumn(ft.Text("Start Time")),
                ft.DataColumn(ft.Text("End Time")),
                ft.DataColumn(ft.Text("Capacity")),
                ft.DataColumn(ft.Text("Room")),
                ft.DataColumn(ft.Text("Actions")),
            ],
            rows=[],
        )

        classes = self.controller.get_all_classes()
        update_table(classes)

        self.content_area.content = ft.Column(
            controls=[
                ft.Row([
                    ft.Text("Class Management", size=28, weight=ft.FontWeight.BOLD),
                    ft.Row([
                        search_field,
                        ft.ElevatedButton("Add Class", icon=ft.Icons.ADD, on_click=lambda _: self._show_class_form())
                    ])
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Divider(),
                ft.Column([ft.Row([data_table], scroll=ft.ScrollMode.ALWAYS)], scroll=ft.ScrollMode.AUTO, expand=True)
            ],
            expand=True
        )
        
        if self.page and update_view:
            self.page.update()

    def _delete_class(self, class_id):
        if self.controller.delete_class(class_id):
            self.page.open(ft.SnackBar(ft.Text("Class deleted successfully")))
            self._load_class_view()
        else:
            self.page.open(ft.SnackBar(ft.Text("Error deleting class")))

    def _show_class_form(self, class_obj=None):
        is_edit = class_obj is not None
        title = "Edit Class" if is_edit else "Add Class"
        
        branches = self.controller.get_all_branches()
        branch_options = [ft.dropdown.Option(key=str(b['branch_id']), text=b['name']) for b in branches]
        
        # Filter for trainers
        trainers = self.controller.get_staff_by_role("Trainer")
        trainer_options = [ft.dropdown.Option(key=str(s['staff_id']), text=s['name']) for s in trainers]

        branch_field = ft.Dropdown(label="Branch", options=branch_options, width=400, value=str(class_obj['branch_id']) if is_edit else None)
        trainer_field = ft.Dropdown(label="Trainer", options=trainer_options, width=400, value=str(class_obj['trainer_id']) if is_edit and class_obj['trainer_id'] else None)
        name_field = ft.TextField(label="Class Name", value=class_obj['class_name'] if is_edit else "", width=400)
        
        # Date and Time Logic
        initial_date = datetime.date.today()
        initial_start_time = datetime.time(9, 0)
        initial_end_time = datetime.time(10, 0)

        if is_edit:
            if isinstance(class_obj['start_time'], str):
                 start_dt = datetime.datetime.fromisoformat(str(class_obj['start_time']))
            else:
                 start_dt = class_obj['start_time']
            
            if isinstance(class_obj['end_time'], str):
                 end_dt = datetime.datetime.fromisoformat(str(class_obj['end_time']))
            else:
                 end_dt = class_obj['end_time']

            initial_date = start_dt.date()
            initial_start_time = start_dt.time()
            initial_end_time = end_dt.time()

        date_text = ft.Text(initial_date.strftime("%Y-%m-%d"), size=16)
        start_time_text = ft.Text(initial_start_time.strftime("%H:%M"), size=16)
        end_time_text = ft.Text(initial_end_time.strftime("%H:%M"), size=16)

        # Pickers
        date_picker = ft.DatePicker(
            first_date=datetime.datetime(2020, 1, 1),
            last_date=datetime.datetime(2030, 12, 31),
            value=initial_date,
            on_change=lambda e: setattr(date_text, 'value', e.control.value.strftime("%Y-%m-%d")) or date_text.update()
        )
        
        start_time_picker = ft.TimePicker(
            value=initial_start_time,
            on_change=lambda e: setattr(start_time_text, 'value', e.control.value.strftime("%H:%M")) or start_time_text.update()
        )

        end_time_picker = ft.TimePicker(
            value=initial_end_time,
            on_change=lambda e: setattr(end_time_text, 'value', e.control.value.strftime("%H:%M")) or end_time_text.update()
        )
        
        date_button = ft.ElevatedButton("Pick Date", icon=ft.Icons.CALENDAR_MONTH, on_click=lambda _: self.page.open(date_picker))
        start_time_button = ft.ElevatedButton("Start Time", icon=ft.Icons.ACCESS_TIME, on_click=lambda _: self.page.open(start_time_picker))
        end_time_button = ft.ElevatedButton("End Time", icon=ft.Icons.ACCESS_TIME, on_click=lambda _: self.page.open(end_time_picker))

        capacity_field = ft.TextField(label="Capacity", value=str(class_obj['capacity']) if is_edit else "", keyboard_type=ft.KeyboardType.NUMBER, width=400)
        room_field = ft.TextField(label="Room Number", value=class_obj['room_number'] if is_edit else "", width=400)

        def save_class(e):
            if not all([branch_field.value, name_field.value, capacity_field.value]):
                self.page.open(ft.SnackBar(ft.Text("Please fill all required fields"), bgcolor=ft.Colors.RED))
                return
            
            try:
                # Combine Date and Time
                date_str = date_text.value
                start_time_str = start_time_text.value
                end_time_str = end_time_text.value
                
                full_start_time = f"{date_str} {start_time_str}:00"
                full_end_time = f"{date_str} {end_time_str}:00"

                if is_edit:
                    self.controller.update_class(
                        class_id=class_obj['class_id'],
                        branch_id=int(branch_field.value),
                        trainer_id=int(trainer_field.value) if trainer_field.value else None,
                        class_name=name_field.value,
                        start_time=full_start_time,
                        end_time=full_end_time,
                        capacity=int(capacity_field.value),
                        room_number=room_field.value
                    )
                    self._show_success_dialog("Class Updated!", on_dismiss=self._load_class_view)
                else:
                    self.controller.create_class(
                        branch_id=int(branch_field.value),
                        trainer_id=int(trainer_field.value) if trainer_field.value else None,
                        class_name=name_field.value,
                        start_time=full_start_time,
                        end_time=full_end_time,
                        capacity=int(capacity_field.value),
                        room_number=room_field.value
                    )
                    self._show_success_dialog("Class Created!", on_dismiss=self._load_class_view)
            except Exception as ex:
                self.page.open(ft.SnackBar(ft.Text(f"Error: {str(ex)}"), bgcolor=ft.Colors.RED))

        self.content_area.content = ft.Column(
            controls=[
                ft.Row([
                    ft.IconButton(ft.Icons.ARROW_BACK, on_click=lambda _: self._load_class_view()),
                    ft.Text(title, size=28, weight=ft.FontWeight.BOLD),
                ]),
                ft.Divider(),
                ft.Container(
                    content=ft.Column([
                        branch_field,
                        trainer_field,
                        name_field,
                        ft.Row([
                            ft.Column([ft.Text("Date"), ft.Row([date_text, date_button])]),
                        ]),
                        ft.Row([
                            ft.Column([ft.Text("Start Time"), ft.Row([start_time_text, start_time_button])]),
                            ft.Column([ft.Text("End Time"), ft.Row([end_time_text, end_time_button])]),
                        ]),
                        capacity_field,
                        room_field,
                        ft.Row([
                            ft.ElevatedButton("Save Class", on_click=save_class, bgcolor=ft.Colors.BLUE_600, color=ft.Colors.WHITE),
                            ft.OutlinedButton("Cancel", on_click=lambda _: self._load_class_view())
                        ])
                    ], spacing=20),
                    padding=20,
                    bgcolor=ft.Colors.WHITE,
                    border_radius=10
                )
            ],
            scroll=ft.ScrollMode.AUTO
        )
        self.page.update()

    def _load_attendance_view(self, update_view=True):
        self._cancel_refresh_timer()
        
        def update_table(attendance_records):
            data_table.rows = [
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(a['member_name'])),
                        ft.DataCell(ft.Text(a['class_name'])),
                        ft.DataCell(ft.Text(str(a['checkin_time']))),
                        ft.DataCell(ft.Text(str(a['checkout_time']) if a['checkout_time'] else "-")),
                        ft.DataCell(ft.Text(str(a['performance_rating']) if a['performance_rating'] else "-")),
                        ft.DataCell(ft.Text(a['notes'] or "-")),
                        ft.DataCell(ft.Row([
                            ft.IconButton(ft.Icons.EXIT_TO_APP, icon_color=ft.Colors.ORANGE, tooltip="Check Out",
                                        disabled=bool(a['checkout_time']),
                                        on_click=lambda _, att=a: self._show_checkout_dialog(att)),
                        ])),
                    ]
                ) for a in attendance_records
            ]
            if self.page:
                self.page.update()

        data_table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Member")),
                ft.DataColumn(ft.Text("Class")),
                ft.DataColumn(ft.Text("Check-in Time")),
                ft.DataColumn(ft.Text("Check-out Time")),
                ft.DataColumn(ft.Text("Rating")),
                ft.DataColumn(ft.Text("Notes")),
                ft.DataColumn(ft.Text("Actions")),
            ],
            rows=[],
        )

        attendance_records = self.controller.get_all_attendance()
        update_table(attendance_records)

        self.content_area.content = ft.Column(
            controls=[
                ft.Row([
                    ft.Text("Attendance Log", size=28, weight=ft.FontWeight.BOLD),
                    ft.ElevatedButton("Check In Member", icon=ft.Icons.LOGIN, on_click=lambda _: self._show_checkin_dialog())
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Divider(),
                ft.Column([ft.Row([data_table], scroll=ft.ScrollMode.ALWAYS)], scroll=ft.ScrollMode.AUTO, expand=True)
            ],
            expand=True
        )
        
        if self.page and update_view:
            self.page.update()

    def _show_checkin_dialog(self):
        classes = self.controller.get_all_classes()
        class_options = [ft.dropdown.Option(key=str(c['class_id']), text=f"{c['class_name']} ({c['start_time']})") for c in classes]
        
        members = self.controller.get_all_members()
        member_options = [ft.dropdown.Option(key=str(m['member_id']), text=m['name']) for m in members]

        class_dropdown = ft.Dropdown(label="Select Class", options=class_options, width=400)
        member_dropdown = ft.Dropdown(label="Select Member", options=member_options, width=400)

        def checkin(e):
            if not class_dropdown.value or not member_dropdown.value:
                self.page.open(ft.SnackBar(ft.Text("Please select both class and member"), bgcolor=ft.Colors.RED))
                return
            
            if self.controller.checkin_member(int(class_dropdown.value), int(member_dropdown.value)):
                self._show_success_dialog("Member Checked In!", on_dismiss=self._load_attendance_view)
                self.page.close(dialog)
            else:
                self.page.open(ft.SnackBar(ft.Text("Error checking in member"), bgcolor=ft.Colors.RED))

        def close_dialog(e):
            self.page.close(dialog)

        dialog = ft.AlertDialog(
            title=ft.Text("Check In Member"),
            content=ft.Column([
                class_dropdown,
                member_dropdown
            ], tight=True, width=400),
            actions=[
                ft.ElevatedButton("Check In", on_click=checkin),
                ft.TextButton("Cancel", on_click=close_dialog)
            ]
        )
        self.page.open(dialog)

    def _show_checkout_dialog(self, attendance):
        rating_field = ft.Dropdown(
            label="Performance Rating (1-5)",
            options=[ft.dropdown.Option(str(i)) for i in range(1, 6)],
            width=400
        )
        notes_field = ft.TextField(label="Notes", multiline=True, width=400)

        def checkout(e):
            rating = int(rating_field.value) if rating_field.value else None
            
            if self.controller.checkout_member(attendance['attendance_id'], rating, notes_field.value):
                self._show_success_dialog("Member Checked Out!", on_dismiss=self._load_attendance_view)
                self.page.close(dialog)
            else:
                self.page.open(ft.SnackBar(ft.Text("Error checking out member"), bgcolor=ft.Colors.RED))

        def close_dialog(e):
            self.page.close(dialog)

        dialog = ft.AlertDialog(
            title=ft.Text(f"Check Out: {attendance['member_name']}"),
            content=ft.Column([
                rating_field,
                notes_field
            ], tight=True, width=400),
            actions=[
                ft.ElevatedButton("Check Out", on_click=checkout),
                ft.TextButton("Cancel", on_click=close_dialog)
            ]
        )
        self.page.open(dialog)

    def _show_maintenance_logs(self, equipment):
        def load_logs():
            logs = self.controller.get_maintenance_logs(equipment['equipment_id'])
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
            if self.controller.delete_maintenance_log(log_id):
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
        
        service_date_field.suffix = ft.IconButton(
            ft.Icons.CALENDAR_MONTH,
            on_click=lambda _: self.page.open(date_picker)
        )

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
        
        next_due_field.suffix = ft.IconButton(
            ft.Icons.CALENDAR_MONTH,
            on_click=lambda _: self.page.open(next_date_picker)
        )

        def save_log(e):
            try:
                self.controller.create_maintenance_log(
                    equipment_id=equipment['equipment_id'],
                    staff_id=None, # Optional, could add staff selector later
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

    def _load_password_requests_view(self):
        print("Loading Password Requests View...")
        
        requests = self.controller.get_password_reset_requests()
        
        columns = [
            ft.DataColumn(ft.Text("Request ID")),
            ft.DataColumn(ft.Text("Email")),
            ft.DataColumn(ft.Text("User Type")),
            ft.DataColumn(ft.Text("Date")),
            ft.DataColumn(ft.Text("Actions")),
        ]
        
        rows = []
        for req in requests:
            rows.append(ft.DataRow(cells=[
                ft.DataCell(ft.Text(str(req['request_id']))),
                ft.DataCell(ft.Text(req['email'])),
                ft.DataCell(ft.Text(req['user_type'])),
                ft.DataCell(ft.Text(str(req['created_at']))),
                ft.DataCell(ft.Row([
                    ft.ElevatedButton("Reset", 
                        style=ft.ButtonStyle(bgcolor=ft.Colors.BLUE, color=ft.Colors.WHITE),
                        on_click=lambda e, r=req: self._show_reset_password_dialog(r)
                    ),
                    ft.IconButton(ft.Icons.CHECK, tooltip="Mark Resolved", 
                        icon_color=ft.Colors.GREEN,
                        on_click=lambda e, r=req: self._resolve_request(r['request_id'], 'Resolved')
                    ),
                    ft.IconButton(ft.Icons.CLOSE, tooltip="Reject", 
                        icon_color=ft.Colors.RED,
                        on_click=lambda e, r=req: self._resolve_request(r['request_id'], 'Rejected')
                    ),
                ])),
            ]))
            
        content = ft.Column([
            ft.Text("Password Reset Requests", size=28, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
            ft.Text("Manage password reset requests from branches.", size=16, color=ft.Colors.GREY_600),
            ft.Divider(),
            ft.DataTable(columns=columns, rows=rows, border=ft.border.all(1, ft.Colors.GREY_300), border_radius=10) if rows else ft.Text("No pending requests.")
        ], scroll=ft.ScrollMode.AUTO)
        
        self.content_area.content = content
        self.page.update()

    def _resolve_request(self, request_id, status):
        if self.controller.resolve_password_reset_request(request_id, status):
            self.page.open(ft.SnackBar(ft.Text(f"Request marked as {status}"), bgcolor=ft.Colors.GREEN))
            self._load_password_requests_view()
        else:
            self.page.open(ft.SnackBar(ft.Text("Error updating request"), bgcolor=ft.Colors.RED))

    def _show_reset_password_dialog(self, request):
        new_password_field = ft.TextField(label="New Password", password=True, can_reveal_password=True)
        
        def save_password(e):
            if not new_password_field.value:
                self.page.open(ft.SnackBar(ft.Text("Please enter a new password"), bgcolor=ft.Colors.RED))
                return
                
            # Reset the password
            if self.controller.reset_branch_password(request['email'], new_password_field.value):
                # Mark request as resolved
                self.controller.resolve_password_reset_request(request['request_id'], 'Resolved')
                self.page.close(dialog)
                self.page.open(ft.SnackBar(ft.Text("Password reset successfully"), bgcolor=ft.Colors.GREEN))
                self._load_password_requests_view()
            else:
                self.page.open(ft.SnackBar(ft.Text("Error resetting password"), bgcolor=ft.Colors.RED))

        def close_dialog(e):
            self.page.close(dialog)

        dialog = ft.AlertDialog(
            title=ft.Text(f"Reset Password for {request['email']}"),
            content=new_password_field,
            actions=[
                ft.ElevatedButton("Reset Password", on_click=save_password),
                ft.TextButton("Cancel", on_click=close_dialog)
            ]
        )
        self.page.open(dialog)
