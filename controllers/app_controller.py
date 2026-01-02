import flet as ft
from models.staff_model import StaffModel
from models.branch_model import BranchModel

class AppController:
    def __init__(self, page: ft.Page):
        self.page = page
        self.staff_model = StaffModel()
        self.branch_model = BranchModel()
        self.current_user = None
        self.user_type = None # 'admin' or 'branch'

    def login(self, email, password):
        # Try Admin/Staff Login first
        user = self.staff_model.authenticate(email, password)
        if user:
            self.current_user = user
            self.user_type = 'admin'
            self.navigate_to_dashboard()
            return True
        
        # Try Branch Login
        branch = self.branch_model.authenticate(email, password)
        if branch:
            self.current_user = branch
            self.user_type = 'branch'
            self.navigate_to_branch_dashboard()
            return True
            
        return False

    def reset_password(self, email, new_password):
        # Try to update Staff password
        if self.staff_model.update_password(email, new_password):
            return True
        
        # Try to update Branch password
        if self.branch_model.update_password(email, new_password):
            return True
            
        return False

    def request_password_reset(self, email):
        # Currently only implemented for Branch as per requirement
        return self.branch_model.create_password_reset_request(email)

    def logout(self):
        self.current_user = None
        self.user_type = None
        self.page.go("/login")

    def navigate_to_dashboard(self):
        print("Navigating to Admin Dashboard...")
        self.page.go("/dashboard")

    def navigate_to_branch_dashboard(self):
        print("Navigating to Branch Dashboard...")
        self.page.go("/branch_dashboard")

    def navigate_to_login(self):
        self.page.go("/login")

    def navigate_to_onboarding(self):
        self.page.go("/onboarding")

