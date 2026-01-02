import flet as ft
import base64
import os

class LoginView(ft.View):
    def __init__(self, page: ft.Page, controller):
        super().__init__(route="/login")
        self.page = page
        self.controller = controller
        self.bgcolor = ft.Colors.WHITE
        self.padding = 0
        
        self.email_field = ft.TextField(label="Email", width=300, border_radius=10, prefix_icon=ft.Icons.EMAIL)
        self.password_field = ft.TextField(label="Password", password=True, can_reveal_password=True, width=300, border_radius=10, prefix_icon=ft.Icons.LOCK)
        
        # Load Lottie
        def load_lottie(filename):
            try:
                filepath = os.path.join("assets", filename)
                with open(filepath, "rb") as f:
                    return base64.b64encode(f.read()).decode("utf-8")
            except Exception as e:
                print(f"Error loading {filename}: {e}")
                return ""
        
        # Use 'welcome.json' for a more engaging login experience
        lottie_anim = load_lottie("welcome.json") 
        if not lottie_anim:
             lottie_anim = load_lottie("track.json")

        # Fallback if no lottie loaded
        animation_content = ft.Icon(ft.Icons.FITNESS_CENTER, size=200, color=ft.Colors.BLUE_600)
        if lottie_anim:
            animation_content = ft.Lottie(src_base64=lottie_anim, width=400, height=400, fit=ft.ImageFit.CONTAIN)

        self.controls = [
            ft.Row([
                # Left Side - Animation
                ft.Container(
                    content=ft.Column([
                        animation_content,
                        ft.Text("Welcome Back!", size=40, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                        ft.Text("Manage your gym efficiently.", size=20, color=ft.Colors.BLUE_700),
                    ], alignment=ft.MainAxisAlignment.CENTER, horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                    expand=True,
                    bgcolor=ft.Colors.BLUE_50,
                    alignment=ft.alignment.center
                ),
                
                # Right Side - Login Form
                ft.Container(
                    content=ft.Column([
                        ft.Text("FitTrack Pro", size=32, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                        ft.Text("Login to your account", size=16, color=ft.Colors.GREY_600),
                        ft.Divider(height=40, color=ft.Colors.TRANSPARENT),
                        self.email_field,
                        ft.Container(height=10),
                        self.password_field,
                        ft.Container(height=20),
                        ft.ElevatedButton("Login", on_click=self._login, width=300, style=ft.ButtonStyle(
                            padding=20, 
                            shape=ft.RoundedRectangleBorder(radius=10),
                            bgcolor=ft.Colors.BLUE_600,
                            color=ft.Colors.WHITE
                        )),
                        ft.TextButton("Forgot Password?", on_click=self._show_forgot_password_dialog)
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, alignment=ft.MainAxisAlignment.CENTER),
                    expand=True,
                    alignment=ft.alignment.center,
                    bgcolor=ft.Colors.WHITE
                )
            ], expand=True, spacing=0)
        ]

    def _show_forgot_password_dialog(self, e):
        email_field = ft.TextField(label="Email", width=300)
        
        def close_dialog(e):
            self.page.dialog.open = False
            self.page.update()

        def send_request(e):
            email = email_field.value
            
            if not email:
                self.page.open(ft.SnackBar(ft.Text("Please enter your email"), bgcolor=ft.Colors.RED))
                return

            if self.controller.request_password_reset(email):
                self.page.open(ft.SnackBar(ft.Text("Password reset request sent to Admin."), bgcolor=ft.Colors.GREEN))
                close_dialog(None)
            else:
                self.page.open(ft.SnackBar(ft.Text("Email not found or request failed."), bgcolor=ft.Colors.RED))

        self.page.dialog = ft.AlertDialog(
            title=ft.Text("Request Password Reset"),
            content=ft.Column([
                ft.Text("Enter your email to request a password reset from the Admin."),
                email_field
            ], height=150, width=350),
            actions=[
                ft.TextButton("Cancel", on_click=close_dialog),
                ft.ElevatedButton("Send Request", on_click=send_request),
            ],
        )
        self.page.open(self.page.dialog)

    def _login(self, e):
        email = self.email_field.value
        password = self.password_field.value
        
        if not email or not password:
             self.page.open(ft.SnackBar(ft.Text("Please enter email and password"), bgcolor=ft.Colors.RED))
             return

        if not self.controller.login(email, password):
            self.page.open(ft.SnackBar(ft.Text("Invalid email or password"), bgcolor=ft.Colors.RED))
