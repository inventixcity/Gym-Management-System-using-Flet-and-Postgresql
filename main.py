import flet as ft
import os
import sys

# Ensure assets path is correct for PyInstaller
if getattr(sys, 'frozen', False):
    os.chdir(sys._MEIPASS)

from views.dashboard_view import DashboardView
from views.onboarding_view import OnboardingView
from views.login_view import LoginView
from views.branch_dashboard_view import BranchDashboardView
from views.branch_add_staff_view import BranchAddStaffView
from views.branch_add_member_view import BranchAddMemberView
from views.branch_add_equipment_view import BranchAddEquipmentView
from controllers.app_controller import AppController

def main(page: ft.Page):
    page.title = "Gym Management System"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window_width = 1200 # Wider for dashboard
    page.window_height = 800
    page.window_resizable = True
    
    # Initialize Controller
    controller = AppController(page)

    def route_change(route):
        page.views.clear()
        
        if page.route == "/onboarding":
            page.views.append(OnboardingView(page, controller))
        elif page.route == "/login":
            page.views.append(LoginView(page, controller))
        elif page.route == "/dashboard":
            page.views.append(DashboardView(page, controller))
        elif page.route == "/branch_dashboard":
            page.views.append(BranchDashboardView(page, controller))
        elif page.route == "/branch/add_staff":
            page.views.append(BranchAddStaffView(page, controller))
        elif page.route == "/branch/add_member":
            page.views.append(BranchAddMemberView(page, controller))
        elif page.route == "/branch/add_equipment":
            page.views.append(BranchAddEquipmentView(page, controller))
        
        page.update()

    def view_pop(view):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop

    # Start at onboarding
    page.go("/onboarding")

if __name__ == "__main__":
    ft.app(target=main, assets_dir="assets")
