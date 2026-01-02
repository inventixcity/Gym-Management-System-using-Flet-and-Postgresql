INSERT INTO MembershipPlan (name, duration_months, fee, signup_fee, description, features, is_active)
VALUES (%s, %s, %s, %s, %s, %s, %s)
RETURNING plan_id;