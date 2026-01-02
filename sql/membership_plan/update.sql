UPDATE MembershipPlan
SET name = %s, duration_months = %s, fee = %s, signup_fee = %s, description = %s, features = %s, is_active = %s
WHERE plan_id = %s;