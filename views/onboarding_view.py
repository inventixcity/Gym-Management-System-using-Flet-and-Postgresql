import flet as ft
import base64
import os

class OnboardingView(ft.View):
    def __init__(self, page: ft.Page, controller):
        super().__init__(route="/onboarding")
        self.page = page
        self.controller = controller
        self.bgcolor = ft.Colors.WHITE
        self.padding = 0
        
        # Helper to load Lottie files as base64
        def load_lottie(filename):
            try:
                filepath = os.path.join("assets", filename)
                with open(filepath, "rb") as f:
                    return base64.b64encode(f.read()).decode("utf-8")
            except Exception as e:
                print(f"Error loading {filename}: {e}")
                return ""

        # Onboarding Slides Data
        self.slides = [
            {
                "title": "Welcome to FitTrack Pro",
                "desc": "The ultimate solution for managing your gym, staff, and members efficiently.",
                "lottie": load_lottie("welcome.json") 
            },
            {
                "title": "Track Progress",
                "desc": "Monitor member attendance, subscriptions, and payments in real-time.",
                "lottie": load_lottie("track.json")
            },
            {
                "title": "Optimize Operations",
                "desc": "Manage equipment maintenance and staff schedules to keep your gym running smoothly.",
                "lottie": load_lottie("optimize.json")
            }
        ]
        self.current_slide = 0

        # UI Components
        self.lottie_container = ft.Container(
            content=ft.Lottie(
                src_base64=self.slides[0]["lottie"],
                repeat=True,
                reverse=False,
                animate=True,
                width=300,
                height=300,
                fit=ft.ImageFit.CONTAIN,
            ),
            alignment=ft.alignment.center,
            height=350,
        )
        
        self.title_text = ft.Text(
            self.slides[0]["title"],
            size=32,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.BLUE_GREY_900,
            text_align=ft.TextAlign.CENTER,
        )
        
        self.desc_text = ft.Text(
            self.slides[0]["desc"],
            size=16,
            color=ft.Colors.BLUE_GREY_500,
            text_align=ft.TextAlign.CENTER,
        )
        
        self.indicator_row = ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=self._build_indicators()
        )

        self.action_button = ft.ElevatedButton(
            content=ft.Container(
                content=ft.Text("Next", size=18, weight=ft.FontWeight.BOLD),
                padding=ft.padding.symmetric(horizontal=40, vertical=15),
            ),
            style=ft.ButtonStyle(
                color=ft.Colors.WHITE,
                bgcolor=ft.Colors.BLUE_600,
                shape=ft.RoundedRectangleBorder(radius=40),
            ),
            on_click=self.next_slide,
        )

        self.controls = [
            ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Container(height=50), # Top Spacer
                        self.lottie_container,
                        ft.Container(height=20),
                        ft.Container(
                            content=ft.Column([
                                self.title_text,
                                ft.Container(height=10),
                                self.desc_text,
                            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                            padding=ft.padding.symmetric(horizontal=40)
                        ),
                        ft.Container(height=30),
                        self.indicator_row,
                        ft.Container(height=30),
                        self.action_button,
                        ft.Container(height=20), # Bottom Spacer
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                alignment=ft.alignment.center,
                expand=True,
                gradient=ft.LinearGradient(
                    begin=ft.alignment.top_center,
                    end=ft.alignment.bottom_center,
                    colors=[ft.Colors.BLUE_50, ft.Colors.WHITE],
                ),
            )
        ]

    def _build_indicators(self):
        indicators = []
        for i in range(len(self.slides)):
            indicators.append(
                ft.Container(
                    width=10 if i == self.current_slide else 8,
                    height=10 if i == self.current_slide else 8,
                    bgcolor=ft.Colors.BLUE_600 if i == self.current_slide else ft.Colors.BLUE_200,
                    border_radius=5,
                    animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
                )
            )
            if i < len(self.slides) - 1:
                indicators.append(ft.Container(width=5))
        return indicators

    def next_slide(self, e):
        if self.current_slide < len(self.slides) - 1:
            self.current_slide += 1
            self.update_slide_content()
        else:
            self.controller.navigate_to_login()

    def update_slide_content(self):
        slide = self.slides[self.current_slide]
        
        # Update Lottie
        self.lottie_container.content.src_base64 = slide["lottie"]
        self.lottie_container.update()
        
        # Update Text
        self.title_text.value = slide["title"]
        self.title_text.update()
        
        self.desc_text.value = slide["desc"]
        self.desc_text.update()
        
        # Update Indicators
        self.indicator_row.controls = self._build_indicators()
        self.indicator_row.update()
        
        # Update Button Text if last slide
        if self.current_slide == len(self.slides) - 1:
            self.action_button.content.content.value = "Get Started"
            self.action_button.update()
