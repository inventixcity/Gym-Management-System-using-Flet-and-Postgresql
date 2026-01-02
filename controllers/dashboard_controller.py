from models.branch_model import BranchModel
from models.staff_model import StaffModel
from models.member_model import MemberModel
from models.equipment_model import EquipmentModel
from models.membership_plan_model import MembershipPlanModel
from models.analytics_model import AnalyticsModel
from models.subscription_model import SubscriptionModel
from models.payment_model import PaymentModel
from models.class_model import ClassModel
from models.attendance_model import AttendanceModel
from models.maintenance_model import MaintenanceModel
from concurrent.futures import ThreadPoolExecutor

class DashboardController:
    def __init__(self, page):
        self.page = page
        self.branch_model = BranchModel()
        self.staff_model = StaffModel()
        self.member_model = MemberModel()
        self.equipment_model = EquipmentModel()
        self.membership_plan_model = MembershipPlanModel()
        # self.analytics_model = AnalyticsModel() # Removed to ensure thread safety
        self.subscription_model = SubscriptionModel()
        self.payment_model = PaymentModel()
        self.class_model = ClassModel()
        self.attendance_model = AttendanceModel()
        self.maintenance_model = MaintenanceModel()

    # Subscription Methods
    def get_all_subscriptions(self):
        return self.subscription_model.get_all_subscriptions()

    def get_member_subscriptions(self, member_id):
        return self.subscription_model.get_member_subscriptions(member_id)

    def create_subscription(self, member_id, plan_id, start_date, payment_method, amount, auto_renewal, transaction_id=None):
        return self.subscription_model.create_subscription(member_id, plan_id, start_date, payment_method, amount, auto_renewal, transaction_id)

    def update_subscription(self, subscription_id, plan_id, start_date, end_date, payment_mode, auto_renewal, status):
        return self.subscription_model.update_subscription(subscription_id, plan_id, start_date, end_date, payment_mode, auto_renewal, status)

    def delete_subscription(self, subscription_id):
        return self.subscription_model.delete_subscription(subscription_id)

    def search_subscriptions(self, term):
        return self.subscription_model.search_subscriptions(term)

    # Payment Methods
    def get_all_payments(self):
        return self.payment_model.get_all_payments()

    # Password Reset Methods
    def get_password_reset_requests(self):
        return self.branch_model.get_pending_password_reset_requests()

    def resolve_password_reset_request(self, request_id, status):
        return self.branch_model.resolve_password_reset_request(request_id, status)

    def reset_branch_password(self, email, new_password):
        return self.branch_model.update_password(email, new_password)

    def get_payments_by_member(self, member_id):
        return self.payment_model.get_payments_by_member(member_id)

    def update_payment(self, payment_id, amount, payment_date, method, status, transaction_id):
        return self.payment_model.update_payment(payment_id, amount, payment_date, method, status, transaction_id)

    def delete_payment(self, payment_id):
        return self.payment_model.delete_payment(payment_id)

    def search_payments(self, term):
        return self.payment_model.search_payments(term)

    def get_analytics_data(self):
        # Use ThreadPoolExecutor to run queries in parallel
        # Must create new AnalyticsModel instances for thread safety (each gets its own DB connection)
        with ThreadPoolExecutor(max_workers=6) as executor:
            future_revenue = executor.submit(lambda: AnalyticsModel().get_revenue_by_branch())
            future_plans = executor.submit(lambda: AnalyticsModel().get_members_by_plan())
            future_status = executor.submit(lambda: AnalyticsModel().get_member_status_distribution())
            future_classes = executor.submit(lambda: AnalyticsModel().get_popular_classes())
            future_peak = executor.submit(lambda: AnalyticsModel().get_peak_hours())
            future_maint = executor.submit(lambda: AnalyticsModel().get_upcoming_maintenance())

            return {
                "revenue_by_branch": future_revenue.result(),
                "members_by_plan": future_plans.result(),
                "member_status": future_status.result(),
                "popular_classes": future_classes.result(),
                "peak_hours": future_peak.result(),
                "upcoming_maintenance": future_maint.result()
            }

    def search_branches(self, term):
        return self.branch_model.search_branches(term)

    def search_staff(self, term):
        return self.staff_model.search_staff(term)

    def search_members(self, term):
        return self.member_model.search_members(term)

    def search_equipment(self, term):
        return self.equipment_model.search_equipment(term)

    def search_plans(self, term):
        return self.membership_plan_model.search_plans(term)

    def get_all_branches(self):
        return self.branch_model.get_all_branches()

    def create_branch(self, name, city, address, postal_code, contact_no, email, operating_hours):
        try:
            return self.branch_model.create_branch(name, city, address, postal_code, contact_no, email, operating_hours)
        except Exception as e:
            if "unique constraint" in str(e).lower():
                if "branch_name_key" in str(e) or "name" in str(e):
                    raise Exception("Branch name already exists")
                elif "branch_contact_no_key" in str(e) or "contact_no" in str(e):
                    raise Exception("Contact number already exists")
            raise e

    def update_branch(self, branch_id, name, city, address, postal_code, contact_no, email, operating_hours):
        try:
            return self.branch_model.update_branch(branch_id, name, city, address, postal_code, contact_no, email, operating_hours)
        except Exception as e:
            if "unique constraint" in str(e).lower():
                if "branch_name_key" in str(e) or "name" in str(e):
                    raise Exception("Branch name already exists")
                elif "branch_contact_no_key" in str(e) or "contact_no" in str(e):
                    raise Exception("Contact number already exists")
            raise e

    def delete_branch(self, branch_id):
        return self.branch_model.delete_branch(branch_id)

    def get_all_staff(self):
        return self.staff_model.get_all_staff()

    def create_staff(self, branch_id, name, role, phone, email, salary, hire_date):
        try:
            return self.staff_model.create_staff(branch_id, name, role, phone, email, salary, hire_date)
        except Exception as e:
            if "unique constraint" in str(e).lower():
                if "staff_email_key" in str(e) or "email" in str(e):
                    raise Exception("Email already exists")
                elif "staff_phone_key" in str(e) or "phone" in str(e):
                    raise Exception("Phone number already exists")
            raise e

    def update_staff(self, staff_id, branch_id, name, role, phone, email, salary, hire_date):
        try:
            return self.staff_model.update_staff(staff_id, branch_id, name, role, phone, email, salary, hire_date)
        except Exception as e:
            if "unique constraint" in str(e).lower():
                if "staff_email_key" in str(e) or "email" in str(e):
                    raise Exception("Email already exists")
                elif "staff_phone_key" in str(e) or "phone" in str(e):
                    raise Exception("Phone number already exists")
            raise e

    def delete_staff(self, staff_id):
        return self.staff_model.delete_staff(staff_id)

    def get_staff_by_role(self, role):
        return self.staff_model.get_staff_by_role(role)

    def get_all_members(self):
        return self.member_model.get_all_members()

    def create_member(self, branch_id, membership_plan_id, name, gender, phone, email, address, status, discount):
        try:
            return self.member_model.create_member(branch_id, membership_plan_id, name, gender, phone, email, address, status, discount)
        except Exception as e:
            if "unique constraint" in str(e).lower():
                if "member_email_key" in str(e) or "email" in str(e):
                    raise Exception("Email already exists")
                elif "member_phone_key" in str(e) or "phone" in str(e):
                    raise Exception("Phone number already exists")
            raise e

    def delete_member(self, member_id):
        return self.member_model.delete_member(member_id)

    def update_member(self, member_id, branch_id, membership_plan_id, name, gender, phone, email, address, status, discount):
        try:
            return self.member_model.update_member(member_id, branch_id, membership_plan_id, name, gender, phone, email, address, status, discount)
        except Exception as e:
            if "unique constraint" in str(e).lower():
                if "member_email_key" in str(e) or "email" in str(e):
                    raise Exception("Email already exists")
                elif "member_phone_key" in str(e) or "phone" in str(e):
                    raise Exception("Phone number already exists")
            raise e

    def get_all_equipment(self):
        return self.equipment_model.get_all_equipment()

    def create_equipment(self, branch_id, name, manufacturer, model_no, purchase_date, warranty_expiry, condition, last_service_date):
        return self.equipment_model.create_equipment(branch_id, name, manufacturer, model_no, purchase_date, warranty_expiry, condition, last_service_date)

    def update_equipment(self, equipment_id, branch_id, name, manufacturer, model_no, purchase_date, warranty_expiry, condition, last_service_date):
        return self.equipment_model.update_equipment(equipment_id, branch_id, name, manufacturer, model_no, purchase_date, warranty_expiry, condition, last_service_date)

    def delete_equipment(self, equipment_id):
        return self.equipment_model.delete_equipment(equipment_id)

    # Membership Plan Methods
    def get_all_plans(self):
        return self.membership_plan_model.get_all_plans()

    def create_plan(self, name, duration_months, fee, signup_fee, description, features, is_active):
        return self.membership_plan_model.create_plan(name, duration_months, fee, signup_fee, description, features, is_active)

    def update_plan(self, plan_id, name, duration_months, fee, signup_fee, description, features, is_active):
        return self.membership_plan_model.update_plan(plan_id, name, duration_months, fee, signup_fee, description, features, is_active)

    def delete_plan(self, plan_id):
        return self.membership_plan_model.delete_plan(plan_id)

    # Class Management
    def get_all_classes(self):
        return self.class_model.get_all_classes()

    def search_classes(self, term):
        return self.class_model.search_classes(term)

    def create_class(self, branch_id, trainer_id, class_name, start_time, end_time, capacity, room_number):
        return self.class_model.create_class(branch_id, trainer_id, class_name, start_time, end_time, capacity, room_number)

    def update_class(self, class_id, branch_id, trainer_id, class_name, start_time, end_time, capacity, room_number):
        return self.class_model.update_class(class_id, branch_id, trainer_id, class_name, start_time, end_time, capacity, room_number)

    def delete_class(self, class_id):
        return self.class_model.delete_class(class_id)

    # Attendance Management
    def checkin_member(self, class_id, member_id):
        return self.attendance_model.checkin_member(class_id, member_id)

    def checkout_member(self, attendance_id, rating, notes):
        return self.attendance_model.checkout_member(attendance_id, rating, notes)

    def get_all_attendance(self):
        return self.attendance_model.get_all_attendance()

    def get_attendance_by_class(self, class_id):
        return self.attendance_model.get_attendance_by_class(class_id)

    # Maintenance Management
    def create_maintenance_log(self, equipment_id, staff_id, service_date, cost, technician_name, remarks, next_due_date):
        return self.maintenance_model.create_log(equipment_id, staff_id, service_date, cost, technician_name, remarks, next_due_date)

    def get_maintenance_logs(self, equipment_id):
        return self.maintenance_model.get_logs_by_equipment(equipment_id)

    def update_maintenance_log(self, log_id, staff_id, service_date, cost, technician_name, remarks, next_due_date):
        return self.maintenance_model.update_log(log_id, staff_id, service_date, cost, technician_name, remarks, next_due_date)

    def delete_maintenance_log(self, log_id):
        return self.maintenance_model.delete_log(log_id)
