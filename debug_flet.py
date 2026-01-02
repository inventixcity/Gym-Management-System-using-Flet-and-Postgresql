import flet as ft
try:
    print("Testing ft.Colors.with_opacity(0.8, ft.Colors.WHITE)...")
    res = ft.Colors.with_opacity(0.8, ft.Colors.WHITE)
    print(f"Result: {res}")
except Exception as e:
    print(f"Error calling ft.Colors.with_opacity: {e}")

try:
    print("Testing ft.Colors.with_opacity(0.8, 'white')...")
    res = ft.Colors.with_opacity(0.8, 'white')
    print(f"Result: {res}")
except Exception as e:
    print(f"Error calling ft.Colors.with_opacity with string: {e}")
