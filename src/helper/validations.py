import re
from datetime import datetime, date
from marshmallow import ValidationError


class Validator:
    @staticmethod
    def validate_first_name(first_name):
        # Validate first name
        if not first_name:
            raise ValidationError("First name is required.")
        elif isinstance(first_name, int):
            raise ValidationError("First name cannot be an integer.")
        elif len(first_name) < 2:
            raise ValidationError("First name must contain at least two characters.")
        elif re.search(r"\b[AEGKMP]\b", str(first_name), re.IGNORECASE):
            raise ValidationError(
                "First name cannot contain the single letters A, E, G, K, M, or P."
            )
        elif re.search(r"[!#\$%&]", first_name):
            raise ValidationError("First name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~]', first_name):
            raise ValidationError("First name cannot contain punctuations.")

    @staticmethod
    def validate_last_name(last_name):
        # Validate last name
        if not last_name:
            raise ValidationError("Last name is required.")
        elif isinstance(last_name, int):
            raise ValidationError("Last name cannot be an integer.")
        elif len(last_name) < 2:
            raise ValidationError("Last name must contain at least two characters.")
        elif re.search(r"\b[AEGKMP]\b", str(last_name), re.IGNORECASE):
            raise ValidationError(
                "Last name cannot contain the single letters A, E, G, K, M, or P."
            )
        elif re.search(r"[!#\$%&]", last_name):
            raise ValidationError("Last name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~]', last_name):
            raise ValidationError("Last name cannot contain punctuations.")

    @staticmethod
    def validate_phone_number(phone_number):
        # Validate phone number
        if phone_number is None:
            raise ValidationError("Phone number is required.")
        elif not isinstance(phone_number, int) and not str(phone_number).isdigit():
            raise ValidationError("Phone number must be numeric.")
        elif len(str(phone_number)) not in [9, 10]:
            raise ValidationError("Phone number must be 9 or 10 digits.")
        elif len(str(phone_number)) == 10 and not str(phone_number).startswith("0"):
            raise ValidationError("Phone number with 10 digits must start with 0.")
        elif len(str(phone_number)) == 9 and str(phone_number).startswith("0"):
            raise ValidationError("Phone number with 9 digits must not start with 0.")
        
    @staticmethod
    def validate_name(name):
        if not name:
            raise ValidationError("Name is required.")
        
    @staticmethod
    def validate_discount_rate(discount_rate):
        if not discount_rate:
            raise ValidationError("Discount rate is required.")
        
    @staticmethod
    def validate_assessment_grade_id(assessment_grade_id):
        if not assessment_grade_id:
            raise ValidationError("Assessment grade is required.")
        
    @staticmethod
    def validate_description(description):
        if not description:
            raise ValidationError("Description is required.")
        
    @staticmethod
    def validate_package_type(package_type):
        if not package_type:
            raise ValidationError("package_type is required.")
        
    @staticmethod
    def validate_definition(definition):
        if not definition:
            raise ValidationError("Definition is required.")

    @staticmethod
    def validate_level_id(level_id):
        if not level_id:
            raise ValidationError("Level ID is required.")
        
    @staticmethod
    def validate_credit_package_id(credit_package_id):
        if not credit_package_id:
            raise ValidationError("Credit Package Id is required.")

    @staticmethod
    def validate_credits(credits):
        if not credits:
            raise ValidationError("Credits is required.")

    @staticmethod
    def validate_value(value):
        if not value:
            raise ValidationError("Value is required.")

    @staticmethod
    def validate_currency_type(currency_type):
        if not currency_type:
            raise ValidationError("Currency type is required.")

    @staticmethod
    def validate_status(status):
        if not status:
            raise ValidationError("Status is required.")

    @staticmethod
    def validate_start_date(start_date):
        if not start_date:
            raise ValidationError("Start date is required and must be a valid date.")

    @staticmethod
    def validate_end_date(end_date):
        if not end_date:
            raise ValidationError("End date is required and must be a valid date.")
        
    @staticmethod
    def validate_create_user_id(create_user_id):
        if not create_user_id:
            raise ValidationError("Create user ID is required.")

    @staticmethod
    def validate_create_user_table_id(create_user_table_id):
        if not create_user_table_id:
            raise ValidationError("Create user table ID is required.")

    @staticmethod
    def validate_user_id(user_id):
        if not user_id:
            raise ValidationError("User ID is required.")

    @staticmethod
    def validate_user_table_id(user_table_id):
        if not user_table_id:
            raise ValidationError("User table ID is required.")
        
    @staticmethod
    def validate_node_mid(node_mid):
        if not node_mid:
            raise ValidationError("Node ID is required.")
        
    @staticmethod
    def validate_expiration_date(expiration_date):
        if not expiration_date:
            raise ValidationError("Expiration date is required.")
        
    @staticmethod
    def validate_available_credits(available_credits):
        if not available_credits:
            raise ValidationError("Available credits is required.")
        
    @staticmethod
    def validate_used_credits(used_credits):
        if not used_credits:
            raise ValidationError("Used credits is required.")
        
    @staticmethod
    def validate_transaction_id(transaction_id):
        if not transaction_id:
            raise ValidationError("Transaction id is required.")

    @staticmethod
    def validate_email(email):
        # Validate email
        if not email:
            raise ValidationError("Email is required.")
        if "@" not in email:
            raise ValidationError("Invalid email format.")
        # Split email into prefix and domain
        prefix, domain = email.split("@")
        # Validate prefix format
        if not re.match(r"^[A-Za-z0-9_.-]+$", prefix):
            raise ValidationError("Invalid email prefix format.")
        # Validate domain format
        if not re.match(r"^(?!-)[A-Za-z0-9-]{1,63}(?<!-)(\.[A-Za-z]{2,})+$", domain):
            raise ValidationError("Invalid email domain format.")

    @staticmethod
    def validate_dob(dob):
        # Validate dob
        if not dob:
            raise ValidationError("Date of birth is required.")
        elif dob:
            try:
                dob_date = datetime.strptime(str(dob), "%Y-%m-%d").date()
            except ValueError:
                raise ValidationError(
                    "Invalid date format. Date of birth should be in 'YYYY-MM-DD' format."
                )
            if dob_date > date.today():
                raise ValidationError("Date of birth cannot be in the future.")

    @staticmethod
    def validate_created_by(created_by):
        # Validate created_by
        if not created_by:
            raise ValidationError("Created by field is required.")
        elif not re.match(r"^[A-Za-z ]{1,20}$", created_by):
            raise ValidationError(
                "Invalid created by format. Name must start with A-Z a-z and have a maximum length of 20 characters."
            )

    @staticmethod
    def validate_created_on(created_on):
        # Validate created_on
        if created_on is not None:
            try:
                datetime.strptime(str(created_on), "%Y-%m-%d").date()
            except ValueError:
                raise ValidationError(
                    "Invalid date format. created on should be in 'YYYY-MM-DD' format."
                )

    @staticmethod
    def validate_gender_id(gender_id):
        # Validate gender_id
        if not gender_id:
            raise ValidationError("Gender is required.")

    @staticmethod
    def validate_status_id(status_id):
        # Validate status_id
        if not status_id:
            raise ValidationError("Status is required.")

    @staticmethod
    def validate_reg_start_date(reg_start_date):
        if reg_start_date is not None:
            try:
                # Try full datetime format first
                datetime.strptime(str(reg_start_date), "%Y-%m-%d %H:%M:%S")
            except ValueError:
                try:
                    # Fallback: try only date format
                    datetime.strptime(str(reg_start_date), "%Y-%m-%d")
                except ValueError:
                    raise ValidationError(
                        "Invalid date format. 'reg_start_date' should be in 'YYYY-MM-DD' or 'YYYY-MM-DD HH:MM:SS' format."
                    )

    @staticmethod
    def validate_registered_on(registered_on):
        if registered_on is not None:
            try:
                # Try full datetime format first
                datetime.strptime(str(registered_on), "%Y-%m-%d %H:%M:%S")
            except ValueError:
                try:
                    # Fallback: try only date format
                    datetime.strptime(str(registered_on), "%Y-%m-%d")
                except ValueError:
                    raise ValidationError(
                        "Invalid date format. 'registered_on' should be in 'YYYY-MM-DD' or 'YYYY-MM-DD HH:MM:SS' format."
                    )

    @staticmethod
    def validate_program_id(program_id):
        # Validate program_id
        if not program_id:
            raise ValidationError("Program id is required.")

    @staticmethod
    def validate_batch_id(batch_id):
        # Validate batch_id
        if not batch_id:
            raise ValidationError("Batch id is required.")

    @staticmethod
    def validate_student_id(stu_id):
        # Validate stu_id
        if not stu_id:
            raise ValidationError("Student id is required.")

    @staticmethod
    def validate_enroll_start_date(enroll_start_date):
       if enroll_start_date is not None:
            try:
                # Try full datetime format first
                datetime.strptime(str(enroll_start_date), "%Y-%m-%d %H:%M:%S")
            except ValueError:
                try:
                    # Fallback: try only date format
                    datetime.strptime(str(enroll_start_date), "%Y-%m-%d")
                except ValueError:
                    raise ValidationError(
                        "Invalid date format. 'enroll_start_date' should be in 'YYYY-MM-DD' or 'YYYY-MM-DD HH:MM:SS' format."
                    )

    @staticmethod
    def validate_offered_course_id(offered_course_id):
        # Validate offered_course_id
        if not offered_course_id:
            raise ValidationError("Offered course id is required.")

    @staticmethod
    def validate_registration_id(registration_id):
        # Validate registration_id
        if not registration_id:
            raise ValidationError("Registration id is required.")

    @staticmethod
    def validate_batch_name(batch_name):
        # Validate batch name
        if not batch_name:
            raise ValidationError("Batch name is required.")
        elif len(batch_name) < 2:
            raise ValidationError("Batch name must contain at least two characters.")
        elif re.search(r"[!#\$%&]", batch_name):
            raise ValidationError("Batch name cannot contain special characters.")
        elif re.search(r"[?.,*\-_^!~+`:;<>=]", batch_name):
            raise ValidationError("Batch name cannot contain punctuations.")

    @staticmethod
    def validate_batch_description(description):
        # Validate batch description
        if len(description) > 100:
            raise ValidationError(
                "The batch description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError("Description cannot contain special characters.")
        elif re.match(r"^[0-9]+$", description):
            raise ValidationError("Description cannot contain an integer")
        elif re.search(r'[!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Description cannot contain punctuations.")

    @staticmethod
    def validate_academicyear_name(academicyear_name):
        # Validate academic year name
        if not academicyear_name:
            raise ValidationError("Accademic year name is required.")
        elif len(academicyear_name) < 2:
            raise ValidationError(
                "Accademic year name must contain at least two characters."
            )
        elif re.search(r"[!#\$%&]", academicyear_name):
            raise ValidationError(
                "Accademic year name cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~]', academicyear_name):
            print(academicyear_name)
            raise ValidationError("Accademic year name cannot contain punctuations.")

    @staticmethod
    def validate_academicyear_description(description):
        # Validate academic year description
        if len(description) > 100:
            raise ValidationError(
                "Description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError("Description cannot contain special characters.")
        elif re.match(r"^[0-9]+$", description):
            raise ValidationError("Description cannot contain an integer")
        elif re.search(r'[!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Description cannot contain punctuations.")

    @staticmethod
    def validate_semester_name(semester_name):
        # Validate semester name
        if not semester_name:
            raise ValidationError("Semester name is required.")
        elif len(semester_name) > 30:
            raise ValidationError(
                "Semester name should not be greater than 30 characters"
            )
        elif len(semester_name) < 2:
            raise ValidationError("Semester name must contain at least two characters.")
        elif re.search(r"[!#\$%&]", semester_name):
            raise ValidationError("Semester name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~]', semester_name):
            print(semester_name)
            raise ValidationError("Semester name cannot contain punctuations.")

    @staticmethod
    def validate_semester_description(description):
        # Validate semester description
        if len(description) > 100:
            raise ValidationError(
                "Description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError("Description cannot contain special characters.")
        elif re.match(r"^[0-9]+$", description):
            raise ValidationError("Description cannot contain an integer")
        elif re.search(r'[!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Description cannot contain punctuations.")

    @staticmethod
    def validate_abs_semester_id(semester_id):
        if not semester_id:
            raise ValidationError("Academic batch semester is required.")

    @staticmethod
    def validate_abs_batch_id(batch_id):
        if not batch_id:
            raise ValidationError("Batch is required.")

    @staticmethod
    def validate_abs_academic_id(accademic_id):
        if not accademic_id:
            raise ValidationError("Academic is required.")

    @staticmethod
    def validate_abs_start_date_id(abs_start_date):
        if not abs_start_date:
            raise ValidationError("Academic batch semester start date is required.")
        if abs_start_date is not None:
            try:
                datetime.strptime(str(abs_start_date), "%Y-%m-%d").date()
            except ValueError:
                raise ValidationError(
                    "Invalid date format. Academic batch semester start date should be in 'YYYY-MM-DD' format."
                )

    @staticmethod
    def validate_abs_end_date_id(abs_end_date):
        if not abs_end_date:
            raise ValidationError("Academic batch semester end date is required.")
        if abs_end_date is not None:
            try:
                datetime.strptime(str(abs_end_date), "%Y-%m-%d").date()
            except ValueError:
                raise ValidationError(
                    "Invalid date format. Academic batch semester start end should be in 'YYYY-MM-DD' format."
                )

    @staticmethod
    def validate_abs_status_id(status_id):
        if not status_id:
            raise ValidationError("Status is required.")

    @staticmethod
    def validate_abs_name(abs_name):
        if not abs_name:
            raise ValidationError("Academic batch name is required.")
        elif len(abs_name) > 30:
            raise ValidationError(
                "Academic batch name should not be greater than 30 characters"
            )
        elif len(abs_name) < 2:
            raise ValidationError(
                "Academic batch name must contain at least two characters."
            )
        elif re.search(r"[!#\$%&]", abs_name):
            raise ValidationError(
                "Academic batch name cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~]', abs_name):
            print(abs_name)
            raise ValidationError("Academic batch name cannot contain punctuations.")

    @staticmethod
    def validate_abs_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError("Description cannot contain special characters.")
        elif re.match(r"^[0-9]+$", description):
            raise ValidationError("Description cannot contain an integer")
        elif re.search(r'[!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Description cannot contain punctuations.")

    @staticmethod
    def validate_title_id(title_id):
        # Validate title id
        if not title_id:
            raise ValidationError("Title is required.")

    @staticmethod
    def validate_employee_id(employee_id):
        # Validate employee id
        if not employee_id:
            raise ValidationError("Employee is required.")

    @staticmethod
    def validate_designation_id(designation_id):
        # Validate designation id
        if not designation_id:
            raise ValidationError("Designation is required.")

    @staticmethod
    def validate_address(address):
        # Validate address
        if not address:
            raise ValidationError("Address is required")
        if not re.match(r"^[A-Za-z0-9\-/,:\s]+$", address):
            raise ValidationError("Address must have valid charactors.")

    @staticmethod
    def validate_address_1(address):
        # Validate address
        if not address:
            raise ValidationError("Address 1 is required")
        if not re.match(r"^[A-Za-z0-9-/,:]+$", address):
            raise ValidationError("Address 1 must have valid charactors.")

    @staticmethod
    def validate_address_2(address):
        # Validate address
        if not address:
            raise ValidationError("Address 2 is required")
        if not re.match(r"^[A-Za-z0-9-/,:]+$", address):
            raise ValidationError("Address 2 must have valid charactors.")

    @staticmethod
    def validate_city_id(city_id):
        # Validate city id
        if not city_id:
            raise ValidationError("City is required.")

    @staticmethod
    def validate_province_id(province_id):
        # Validate province id
        if not province_id:
            raise ValidationError("Province is required.")

    @staticmethod
    def validate_postalcode(postalcode):
        # Validate postal code
        if not postalcode:
            raise ValidationError("Postalcode is required.")

    @staticmethod
    def validate_country_id(country_id):
        # Validate country id
        if not country_id:
            raise ValidationError("Country is required.")

    @staticmethod
    def validate_program_name(name):
        if not name:
            raise ValidationError("Program name is required!")
        if len(name) > 60:
            raise ValidationError("Program name should not be greater than 60 characters!")
        elif isinstance(name, int):
            raise ValidationError("Program name cannot be an integer!")

            raise ValidationError("Program name cannot be an integer!")

    @staticmethod
    def validate_program_duration(duration):
        if not duration:
            raise ValidationError("Program Duration is required.")

    @staticmethod
    def validate_program_duration_unit(duration_unit):
        if not duration_unit:
            raise ValidationError("Program duration unit is required.")

    @staticmethod
    def validate_program_status_id(status_id):
        if not status_id:
            raise ValidationError("Status is required.")

    @staticmethod
    def validate_program_department_id(department_id):
        if not department_id:
            raise ValidationError("Department is required.")

    @staticmethod
    def validate_program_requirement_name(program_req_name):
        if not program_req_name:
            raise ValidationError("Program requirement name is required.")
        elif len(program_req_name) > 30:
            raise ValidationError(
                "Program requirement should not be greater than 35 characters"
            )
        elif re.search(r"[!#\$%&]", program_req_name):
            raise ValidationError(
                "Program requirement name cannot contain special characters."
            )

    @staticmethod
    def validate_program_requirement_status_id(status_id):
        if not status_id:
            raise ValidationError("Status id is required.")

    @staticmethod
    def validate_program_requirement_program_id(program_id):
        if not program_id:
            raise ValidationError("Program id is required.")

    @staticmethod
    def validate_address_type_name(name):
        if not name:
            raise ValidationError("Address type name is required.")
        if len(name) > 30:
            raise ValidationError(
                "Address type name should not be greater than 30 characters"
            )
        elif isinstance(name, int):
            raise ValidationError("Address type name cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Address type name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError(
                "Address type name cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Address type name cannot contain punctuations.")

    @staticmethod
    def validate_address_type_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Address type description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Address type description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError(
                "Address type description cannot contain punctuations."
            )
        elif isinstance(description, int):
            raise ValidationError("Address type description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("Address type description cannot contain an integer")

    @staticmethod
    def validate_status_name(name):
        if not name:
            raise ValidationError("Status name is required.")
        if len(name) > 30:
            raise ValidationError(
                "Status name should not be greater than 30 characters"
            )
        elif isinstance(name, int):
            raise ValidationError("Status name cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Status name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Status name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Status name cannot contain punctuations.")

    @staticmethod
    def validate_status_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Status description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Status description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Status description cannot contain punctuations.")
        elif isinstance(description, int):
            raise ValidationError("Status description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("Status description cannot contain an integer")

    @staticmethod
    def validate_status_type_id(type_id):
        if not type_id:
            raise ValidationError("Type id is required.")

    @staticmethod
    def validate_status_type_name(name):
        if not name:
            raise ValidationError("Status type name is required.")
        if len(name) > 30:
            raise ValidationError(
                "Status type name should not be greater than 30 characters"
            )
        elif isinstance(name, int):
            raise ValidationError("Status type name cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Status type name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Status type name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Status type name cannot contain punctuations.")

    @staticmethod
    def validate_status_type_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Status type description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Status type description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError(
                "Status type description cannot contain punctuations."
            )
        elif isinstance(description, int):
            raise ValidationError("Status type description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("Status type description cannot contain an integer")

    @staticmethod
    def validate_country_name(name):
        if not name:
            raise ValidationError("Country name is required.")
        if len(name) > 30:
            raise ValidationError(
                "Country name should not be greater than 30 characters"
            )
        elif isinstance(name, int):
            raise ValidationError("Country name cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Country name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Country name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Country name cannot contain punctuations.")

    @staticmethod
    def validate_country_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Country description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Country description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Country description cannot contain punctuations.")
        elif isinstance(description, int):
            raise ValidationError("Country description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("Country description cannot contain an integer")

    @staticmethod
    def validate_province_name(name):
        if not name:
            raise ValidationError("Province name is required.")
        if len(name) > 30:
            raise ValidationError(
                "Province name should not be greater than 30 characters"
            )
        elif isinstance(name, int):
            raise ValidationError("Province name cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Province name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Province name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Province name cannot contain punctuations.")

    @staticmethod
    def validate_province_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Province description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Province description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Province description cannot contain punctuations.")
        elif isinstance(description, int):
            raise ValidationError("Province description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("Province description cannot contain an integer")

    @staticmethod
    def validate_city_name(name):
        if not name:
            raise ValidationError("City name is required.")
        if len(name) > 30:
            raise ValidationError("City name should not be greater than 30 characters")
        elif isinstance(name, int):
            raise ValidationError("City name cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("City name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("City name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("City name cannot contain punctuations.")

    @staticmethod
    def validate_city_description(description):
        if len(description) > 100:
            raise ValidationError(
                "City description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError("City description cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("City description cannot contain punctuations.")
        elif isinstance(description, int):
            raise ValidationError("City description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("City description cannot contain an integer")

    @staticmethod
    def validate_gender_name(name):
        if not name:
            raise ValidationError("Gender name is required.")
        if len(name) > 30:
            raise ValidationError(
                "Gender name should not be greater than 30 characters"
            )
        elif isinstance(name, int):
            raise ValidationError("Gender name cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Gender name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Gender name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Gender name cannot contain punctuations.")

    @staticmethod
    def validate_address_type_name(name):
        if not name:
            raise ValidationError("Address type name is required.")
        if len(name) > 30:
            raise ValidationError(
                "Address type name should not be greater than 30 characters"
            )
        elif isinstance(name, int):
            raise ValidationError("Address type name cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Address type name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Address type name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Address type name cannot contain punctuations.")
        
    @staticmethod
    def validate_address_type_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Address type description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Address type description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Address type description cannot contain punctuations.")
        elif isinstance(description, int):
            raise ValidationError("Address type description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("Address type description cannot contain an integer")
        
    @staticmethod
    def validate_qualification_type_name(name):
        if not name:
            raise ValidationError("Qualification type name is required.")
        if len(name) > 30:
            raise ValidationError(
                "Qualification type name should not be greater than 30 characters"
            )
        elif isinstance(name, int):
            raise ValidationError("Qualification type name cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Qualification type name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Qualification type name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Qualification type name cannot contain punctuations.")

    @staticmethod
    def validate_qualification_type_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Qualification type description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Qualification type description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Qualification type description cannot contain punctuations.")
        elif isinstance(description, int):
            raise ValidationError("Qualification type description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("Qualification type description cannot contain an integer")
        
    @staticmethod
    def validate_document_type_name(name):
        if not name:
            raise ValidationError("Document type name is required.")
        if len(name) > 30:
            raise ValidationError(
                "Document type name should not be greater than 30 characters"
            )
        elif isinstance(name, int):
            raise ValidationError("Document type name cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Document type name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Document type name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Document type name cannot contain punctuations.")

    @staticmethod
    def validate_document_type_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Document type description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Document type description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Document type description cannot contain punctuations.")
        elif isinstance(description, int):
            raise ValidationError("Document type description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("Document type description cannot contain an integer")

    @staticmethod
    def validate_id_type_name(name):
        if not name:
            raise ValidationError("ID type name is required.")
        if len(name) > 30:
            raise ValidationError(
                "ID type name should not be greater than 30 characters"
            )
        elif isinstance(name, int):
            raise ValidationError("ID type name cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("ID type name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("ID type name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("ID type name cannot contain punctuations.")

    @staticmethod
    def validate_id_type_description(description):
        if len(description) > 100:
            raise ValidationError(
                "ID type description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "ID type description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("ID type description cannot contain punctuations.")
        elif isinstance(description, int):
            raise ValidationError("ID type description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("ID type description cannot contain an integer")
        
    @staticmethod
    def validate_nationality_type_name(name):
        if not name:
            raise ValidationError("Nationality type name is required.")
        if len(name) > 30:
            raise ValidationError(
                "Nationality type name should not be greater than 30 characters"
            )
        elif isinstance(name, int):
            raise ValidationError("Nationality type name cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Nationality type name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Nationality type name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Nationality type name cannot contain punctuations.")

    @staticmethod
    def validate_nationality_type_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Nationality type description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Nationality type description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Nationality type description cannot contain punctuations.")
        elif isinstance(description, int):
            raise ValidationError("Nationality type description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("Nationality type description cannot contain an integer")

    @staticmethod
    def validate_designation_name(name):
        if not name:
            raise ValidationError("Designation name is required.")
        if len(name) > 30:
            raise ValidationError(
                "Designation name should not be greater than 30 characters"
            )
        elif isinstance(name, int):
            raise ValidationError("Designation name cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Designation name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Designation name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Designation name cannot contain punctuations.")

    @staticmethod
    def validate_gender_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Gender description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Gender description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Gender description cannot contain punctuations.")
        elif isinstance(description, int):
            raise ValidationError("Gender description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("Gender description cannot contain an integer")

    @staticmethod
    def validate_title_name(name):
        if not name:
            raise ValidationError("Title name is required.")
        if len(name) > 30:
            raise ValidationError("Title name should not be greater than 30 characters")
        elif isinstance(name, int):
            raise ValidationError("Title name cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Title name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Title name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Title name cannot contain punctuations.")

    @staticmethod
    def validate_title_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Title description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Title description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Title description cannot contain punctuations.")
        elif isinstance(description, int):
            raise ValidationError("Title description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("Title description cannot contain an integer")

    @staticmethod
    def validate_cal_event_type_name(name):
        if not name:
            raise ValidationError("Calendar event type is required.")
        if len(name) > 30:
            raise ValidationError("Calendar event type should not be greater than 30 characters")
        elif isinstance(name, int):
            raise ValidationError("Calendar event type cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Calendar event type cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Calendar event type cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Calendar event type cannot contain punctuations.")

    @staticmethod
    def validate_cal_event_type_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Calendar event type description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Calendar event type description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Calendar event type description cannot contain punctuations.")
        elif isinstance(description, int):
            raise ValidationError("Calendar event type description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("Calendar event type description cannot contain an integer")
        
    @staticmethod
    def validate_payment_method_name(name):
        if not name:
            raise ValidationError("Payment method is required.")
        if len(name) > 30:
            raise ValidationError("Payment method should not be greater than 30 characters")
        elif isinstance(name, int):
            raise ValidationError("Payment method cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Payment method cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Payment method cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Payment method cannot contain punctuations.")

    @staticmethod
    def validate_payment_method_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Payment method description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Payment method description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Payment method description cannot contain punctuations.")
        elif isinstance(description, int):
            raise ValidationError("Payment method description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("Payment method description cannot contain an integer")
     
    @staticmethod
    def validate_announcement_topic_name(name):
        if not name:
            raise ValidationError("Announcement topic is required.")
        if len(name) > 30:
            raise ValidationError("Announcement topic should not be greater than 30 characters")
        elif isinstance(name, int):
            raise ValidationError("Announcement topic cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Announcement topic cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Announcement topic cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Announcement topic cannot contain punctuations.")
   
    @staticmethod
    def validate_announcement_topic_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Announcement topic description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Announcement topic description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Announcement topic description cannot contain punctuations.")
        elif isinstance(description, int):
            raise ValidationError("Announcement topic description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("Announcement topic description cannot contain an integer")
   
    @staticmethod
    def validate_designation_name(name):
        if not name:
            raise ValidationError("Designation name is required.")
        if len(name) > 30:
            raise ValidationError(
                "Designation name should not be greater than 30 characters"
            )
        elif isinstance(name, int):
            raise ValidationError("Designation name cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Designation name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Designation name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Designation name cannot contain punctuations.")

    @staticmethod
    def validate_designation_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Designation description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Designation description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError(
                "Designation description cannot contain punctuations."
            )
        elif isinstance(description, int):
            raise ValidationError("Designation description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("Designation description cannot contain an integer")

    @staticmethod
    def validate_subject_name(name):
        if not name:
            raise ValidationError("Subject name is required.")
        if len(name) > 30:
            raise ValidationError(
                "Subject name should not be greater than 30 characters"
            )
        elif isinstance(name, int):
            raise ValidationError("Subject name cannot be an integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Subject name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Subject name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Subject name cannot contain punctuations.")

    @staticmethod
    def validate_subject_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Subject description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Subject description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError("Subject description cannot contain punctuations.")
        elif isinstance(description, int):
            raise ValidationError("Subject description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError("Subject description cannot contain an integer")

    @staticmethod
    def validate_course_name(name):
        if not name:
            raise ValidationError("Course name is required.")
        if len(name) > 60:
            raise ValidationError("Course name should not be greater than 60 characters")
        elif isinstance(name, int):
            raise ValidationError("Course name cannot be an integer")

    @staticmethod
    def validate_subject_id(subject_id):
        if not subject_id:
            raise ValidationError("Subject id is required.")

    @staticmethod
    def validate_teacher_id(teacher_id):
        if not teacher_id:
            raise ValidationError("Teacher id is required.")

    @staticmethod
    def validate_offered_course_name(offered_course_name):
        if not offered_course_name:
            raise ValidationError("Offered course name is required.")
        elif len(offered_course_name) > 30:
            raise ValidationError(
                "Program name should not be greater than 30 characters"
            )
        elif re.search(r"[!#\$%&]", offered_course_name):
            raise ValidationError("Program name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', offered_course_name):
            print(offered_course_name)
            raise ValidationError("Program name cannot contain punctuations.")

    @staticmethod
    def validate_offered_course_description(description):
        if len(description) > 100:
            raise ValidationError(
                "Offered course description should not be greater than 100 characters"
            )
        elif re.search(r"[!#\$%&]", description):
            raise ValidationError(
                "Offered course description cannot contain special characters."
            )
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', description):
            raise ValidationError(
                "Offered course description cannot contain punctuations."
            )
        elif isinstance(description, int):
            raise ValidationError("Offered course description cannot be an integer")
        elif re.search(r"[0-9]", description):
            raise ValidationError(
                "Offered course description cannot contain an integer"
            )

    @staticmethod
    def validate_program_course_id(program_course_id):
        if not program_course_id:
            raise ValidationError("Program course id is required.")

    @staticmethod
    def validate_abs_id(abs_id):
        if not abs_id:
            raise ValidationError("Academic Batch Semester id is required.")

    @staticmethod
    def validate_accademic_id(accademic_id):
        if not accademic_id:
            raise ValidationError("Accademic id is required.")

    @staticmethod
    def validate_course_id(course_id):
        if not course_id:
            raise ValidationError("Course id is required.")

    @staticmethod
    def validate_student_address_type_id(address_type_id):
        if not address_type_id:
            raise ValidationError("Address type id is required")
        
    @staticmethod
    def validate_student_qualifications_type(qualification_type_id):
        if not qualification_type_id:
            raise ValidationError("Qualification type id is required")
        
            
    @staticmethod
    def validate_student_uploads_type(document_type):
        if not document_type:
            raise ValidationError("Document type id is required")
        
    @staticmethod
    def validate_student_qualifications_id(student_qualifications_id):
        if not student_qualifications_id:
            raise ValidationError("Student qualifications id is required")
        
    @staticmethod
    def validate_upload_id(upload_id):
        if not upload_id:
            raise ValidationError("Upload id is required")

    @staticmethod
    def create_validation_error_message(key):
        if key == "student_address_type_id":
            return "Student address type required"
        elif key == "postalcode":
            return "Postal code is required."
        elif key == "status":
            return "Status is required."
        elif key == "student_id":
            return "Student id is required."
        elif key == "country_id":
            return "Country is required."
        elif key == "province_id":
            return "Province is required."
        elif key == "city_id":
            return "City is required."
        
    #question_schema/assessment_schema
    @staticmethod
    def validate_author(name):
        if not name:
            raise ValidationError("Author name is required!")
        elif isinstance(name, int):
            raise ValidationError("Author name cannot be a integer!")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Author name cannot contain an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Author name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Author name cannot contain punctuations!")
        
    @staticmethod
    def validate_category(name):
        if not name:
            raise ValidationError("Category name is required!")
        if len(name) > 60:
            raise ValidationError(
                "Category name should not be greater than 60 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Category name cannot be an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Category name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Category name cannot contain punctuations!")
        
    @staticmethod
    def validate_chapter(name):
        if not name:
            raise ValidationError("Chapter name is required!")
        if len(name) > 30:
            raise ValidationError(
                "Chapter name should not be greater than 30 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Chapter name cannot be an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Chapter name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Chapter name cannot contain punctuations!")

    @staticmethod
    def validate_author_type(name):
        if not name:
            raise ValidationError("Author type name is required!")
        if len(name) > 30:
            raise ValidationError(
                "Author type name should not be greater than 30 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Author type name cannot be an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Author type name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Author type name cannot contain punctuations!")
        
    @staticmethod
    def validate_difficulty_type(name):
        if not name:
            raise ValidationError("Difficulty type name is required!")
        if len(name) > 30:
            raise ValidationError(
                "Difficulty type name should not be greater than 30 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Difficulty type name cannot be an integer!")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Difficulty type name cannot contain an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Difficulty type name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Difficulty type name cannot contain punctuations!")
        
    @staticmethod
    def validate_grade(name):
        if not name:
            raise ValidationError("Grade name is required!")
        if len(name) > 30:
            raise ValidationError(
                "Grade name should not be greater than 30 characters!"
            )
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Grade name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Grade name cannot contain punctuations!")
        
    @staticmethod
    def validate_language(name):
        if not name:
            raise ValidationError("Language name is required!")
        if len(name) > 30:
            raise ValidationError(
                "Language name should not be greater than 30 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Language name cannot be an integer!")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Language name cannot contain an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Language name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Language name cannot contain punctuations!")
        
    @staticmethod
    def validate_privilege(name):
        if not name:
            raise ValidationError("Privilege name is required!")
        if len(name) > 30:
            raise ValidationError(
                "Privilege name should not be greater than 30 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Privilege name cannot be an integer!")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Privilege name cannot contain an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Privilege name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Privilege name cannot contain punctuations!")
        
    @staticmethod
    def validate_source(name):
        if not name:
            raise ValidationError("Source name is required!")
        if len(name) > 30:
            raise ValidationError(
                "Source name should not be greater than 30 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Source name cannot be an integer!")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Source name cannot contain an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Source name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Source name cannot contain punctuations!")
        
    @staticmethod
    def validate_subject(name):
        if not name:
            raise ValidationError("Subject name is required!")
        if len(name) > 30:
            raise ValidationError(
                "Subject name should not be greater than 30 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Subject name cannot be an integer!")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Subject name cannot contain an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Subject name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Subject name cannot contain punctuations!")
        
    @staticmethod
    def validate_term(name):
        if not name:
            raise ValidationError("Term name is required!")
        if len(name) > 30:
            raise ValidationError(
                "Term name should not be greater than 30 characters!"
            )
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Term name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Term name cannot contain punctuations!")
        
    @staticmethod
    def validate_year(name):
        if not name:
            raise ValidationError("Year name is required!")
        if len(name) > 30:
            raise ValidationError(
                "Year name should not be greater than 30 characters!"
            )
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Year name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Year name cannot contain punctuations!")
        
    @staticmethod
    def validate_question_type(name):
        if not name:
            raise ValidationError("Question type name is required!")
        if len(name) > 30:
            raise ValidationError(
                "Question type name should not be greater than 30 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Question type name cannot be an integer!")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Question type name cannot contain an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Question type name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Question type name cannot contain punctuations!")

    @staticmethod
    def validate_question_answer_type(name):
        if not name:
            raise ValidationError("Question answer type name is required!")
        if len(name) > 30:
            raise ValidationError(
                "Question answer type name should not be greater than 30 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Question answer type name cannot be an integer!")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Question answer type name cannot contain an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Question answer type name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Question answer type name cannot contain punctuations!")

    @staticmethod
    def validate_passage_type_name(name):
        if not name:
            raise ValidationError("Passage type name is required!")
        if len(name) > 60:
            raise ValidationError(
                "Passage type name should not be greater than 60 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Passage type name cannot be an integer!")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Passage type name cannot contain an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Passage type name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Passage type name cannot contain punctuations!")

    @staticmethod
    def validate_passage_title(name):
        if not name:
            raise ValidationError("Passage title name is required!")
        if len(name) > 60:
            raise ValidationError(
                "Passage title name should not be greater than 60 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Passage title name cannot be an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Passage title name cannot contain special characters!")
        
    @staticmethod
    def validate_no_of_attempts(no_of_attempts):
        if not no_of_attempts:
            raise ValidationError("No of attempts is required!")
        elif isinstance(no_of_attempts, str):
            raise ValidationError("No of attempts cannot be a string!")

    @staticmethod
    def validate_form_type(name):
        if not name:
            raise ValidationError("Form type name is required.")
        elif isinstance(name, int):
            raise ValidationError("Form type name cannot be a integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Form type name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Form type name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Form type name cannot contain punctuations.")

    @staticmethod
    def validate_table_log_table_name(name):
        if not name:
            raise ValidationError("Table log table name is required.")
        elif isinstance(name, int):
            raise ValidationError("Table log table name cannot be a integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Table log table name cannot contain an integer")

    @staticmethod
    def validate_table_display_field_name(name):
        if not name:
            raise ValidationError("Table display field name is required.")
        elif isinstance(name, int):
            raise ValidationError("Table display field name cannot be a integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Table display field name cannot contain an integer")

    @staticmethod
    def validate_form_list_title(name):
        if not name:
            raise ValidationError("Form list title is required.")
        elif isinstance(name, int):
            raise ValidationError("Form list title cannot be a integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Form list title cannot contain an integer")

    @staticmethod
    def validate_tenant_name(name):
        if not name:
            raise ValidationError("Tenant name is required.")
        elif isinstance(name, int):
            raise ValidationError("Tenant name cannot be a integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Tenant name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Tenant name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Tenant name cannot contain punctuations.")

    @staticmethod
    def validate_global_parameter_name(name):
        if not name:
            raise ValidationError("Global parameter name is required.")
        elif isinstance(name, int):
            raise ValidationError("Global parameter name cannot be a integer")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Global parameter name cannot contain an integer")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Global parameter name cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Global parameter name cannot contain punctuations.")

    @staticmethod
    def validate_tenant_logo_title(title):
        if not title:
            raise ValidationError("Tenant logo title is required.")
        elif isinstance(title, int):
            raise ValidationError("Tenant logo title cannot be a integer")
        elif re.search(r"[0-9]", title):
            raise ValidationError("Tenant logo title cannot contain an integer")
        elif re.search(r"[!#\$%&]", title):
            raise ValidationError("Tenant logo title cannot contain special characters.")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', title):
            raise ValidationError("Tenant logo title cannot contain punctuations.")

    @staticmethod
    def validate_unit(unit):
        if not unit:
            raise ValidationError("Unit name is required!")
        if len(unit) > 8:
            raise ValidationError(
                "Unit name should not be greater than 8 characters!"
            )
        elif isinstance(unit, int):
            raise ValidationError("Unit name cannot be an integer!")
        elif re.search(r"[0-9]", unit):
            raise ValidationError("Unit name cannot contain an integer!")
        elif re.search(r"[!#\$%&]", unit):
            raise ValidationError("Unit name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', unit):
            raise ValidationError("Unit name cannot contain punctuations!")

    @staticmethod
    def validate_grade_scale(scale, min_marks, max_marks):
        if not scale:
            raise ValidationError("Grade is required!")
        if len(scale) > 5:
            raise ValidationError(
                "Grade should not be greater than 5 characters!"
            )
        if min_marks < 0 or min_marks > 100:
            raise ValidationError(
                "Minimum marks should be between 0 and 100!"
            )
        if max_marks < 0 or max_marks > 100:
            raise ValidationError(
                "Maximum marks should be between 0 and 100!"
            )
        elif isinstance(scale, int):
            raise ValidationError("Grade cannot be an integer!")
        elif re.search(r"[0-9]", scale):
            raise ValidationError("Grade cannot contain an integer!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', scale):
            raise ValidationError("Grade cannot contain punctuations!")

    @staticmethod
    def validate_assessment_status(name):
        if not name:
            raise ValidationError("Status name is required1")
        if len(name) > 30:
            raise ValidationError(
                "Status name should not be greater than 30 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Status name cannot be an integer!")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Status name cannot contain an intege!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Status name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Status name cannot contain punctuations!")

    @staticmethod
    def validate_notation(notation_type):
        if not notation_type:
            raise ValidationError("Notation type name is required!")
        if len(notation_type) > 30:
            raise ValidationError(
                "Notation type name should not be greater than 30 characters!"
            )
        elif isinstance(notation_type, int):
            raise ValidationError("Notation type name cannot be an integer!")
        elif re.search(r"[0-9]", notation_type):
            raise ValidationError("Notation type name cannot contain an intege!")
        elif re.search(r"[!#\$%&]", notation_type):
            raise ValidationError("Notation type name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', notation_type):
            raise ValidationError("Notation type name cannot contain punctuations!")

    @staticmethod
    def validate_credit_category_status(name):
        if not name:
            raise ValidationError("Status name is required1")
        if len(name) > 30:
            raise ValidationError(
                "Status name should not be greater than 30 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Status name cannot be an integer!")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Status name cannot contain an intege!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Status name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Status name cannot contain punctuations!")

    @staticmethod
    def validate_config_name(name):
        if not name:
            raise ValidationError("AppConfig Name is required1")
        if len(name) > 128:
            raise ValidationError(
                "AppConfig Name should not be greater than 128 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("AppConfig Name cannot be an integer!")
        elif re.search(r"[0-9]", name):
            raise ValidationError("AppConfig Name cannot contain an intege!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("AppConfig Name cannot contain special characters!")

    @staticmethod
    def validate_user_type(name):
        if not name:
            raise ValidationError("User type name is required!")
        if len(name) > 30:
            raise ValidationError(
                "User type name should not be greater than 30 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("User type name cannot be an integer!")
        elif re.search(r"[0-9]", name):
            raise ValidationError("User type name cannot contain an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("User type name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("User type name cannot contain punctuations!")

    @staticmethod
    def validate_role_name(name):
        if not name:
            raise ValidationError("Role name is required!")
        if len(name) > 30:
            raise ValidationError(
                "Role name should not be greater than 30 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Role name cannot be an integer!")
        elif re.search(r"[0-9]", name):
            raise ValidationError("Role name cannot contain an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Role name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Role name cannot contain punctuations!")

    @staticmethod
    def validate_role_code(name):
        if not name:
            raise ValidationError("Role code is required!")
        if len(name) > 30:
            raise ValidationError("Role code should not be greater than 5 characters!")
        elif isinstance(name, int):
            raise ValidationError("Role code cannot be an integer!")
        elif re.search(r"[a-z]", name):  
            raise ValidationError("Role code can only contain uppercase letters!")  
        elif re.search(r"[0-9]", name):
            raise ValidationError("Role code cannot contain an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Role code cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Role code cannot contain punctuations!")

    @staticmethod
    def validate_currency_type_name(name):
        if not name:
            raise ValidationError("Currency type name is required!")
        if len(name) > 5:
            raise ValidationError(
                "Currency type name should not be greater than 5 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Currency type name cannot be an integer!")
        elif re.search(r"[a-z]", name):  
            raise ValidationError("Currency type can only contain uppercase letters!")  
        elif re.search(r"[0-9]", name):
            raise ValidationError("Currency type name cannot contain an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Currency type name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Currency type name cannot contain punctuations!")

    @staticmethod
    def validate_exam_category_name(name):
        if not name:
            raise ValidationError("Exam category name is required!")
        if len(name) > 60:
            raise ValidationError(
                "Exam category name should not be greater than 60 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Exam category name cannot be an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Exam category name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Exam category name cannot contain punctuations!")

    @staticmethod
    def validate_purchase_method_name(name):
        if not name:
            raise ValidationError("Purchase method name is required!")
        if len(name) > 60:
            raise ValidationError(
                "Purchase method name should not be greater than 60 characters!"
            )
        elif isinstance(name, int):
            raise ValidationError("Purchase method name cannot be an integer!")
        elif re.search(r"[!#\$%&]", name):
            raise ValidationError("Purchase method name cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', name):
            raise ValidationError("Purchase method name cannot contain punctuations!")

    @staticmethod
    def validate_assessment_title(name):
        if not name:
            raise ValidationError("Assessment title is required!")
        if len(name) > 128:
            raise ValidationError(
                "Assessment title should not be greater than 128 characters!"
            )

    @staticmethod
    def validate_node_group_title(title):
        if not title:
            raise ValidationError("Node group title is required!")
        if len(title) > 60:
            raise ValidationError(
                "Node group title should not be greater than 60 characters!"
            )
        elif isinstance(title, int):
            raise ValidationError("Node group title cannot be an integer!")
        elif re.search(r"[!#\$%&]", title):
            raise ValidationError("Node group title cannot contain special characters!")
        elif re.search(r'[!"#$%&\'()*+,.:;<=>?@[\\]^_`{|}~]', title):
            raise ValidationError("Node group title cannot contain punctuations!")

    @staticmethod
    def validate_institution_name(name):
        if not name:
            raise ValidationError("Institution name is required!")
        if len(name) > 60:
            raise ValidationError("Institution name should not be greater than 60 characters!")
        elif isinstance(name, int):
            raise ValidationError("Institution name cannot be an integer!")

    @staticmethod
    def validate_faculty_name(name):
        if not name:
            raise ValidationError("Faculty name is required!")
        if len(name) > 60:
            raise ValidationError("Faculty name should not be greater than 60 characters!")
        elif isinstance(name, int):
            raise ValidationError("Faculty name cannot be an integer!")

    @staticmethod
    def validate_department_name(name):
        if not name:
            raise ValidationError("Department name is required!")
        if len(name) > 60:
            raise ValidationError("Department name should not be greater than 60 characters!")
        elif isinstance(name, int):
            raise ValidationError("Department name cannot be an integer!")

    @staticmethod
    def validate_level_name(name):
        if not name:
            raise ValidationError("Level name is required!")
        if len(name) > 60:
            raise ValidationError("Level name should not be greater than 60 characters!")
        elif isinstance(name, int):
            raise ValidationError("Level name cannot be an integer!")

            raise ValidationError("Level name cannot be an integer!")

    @staticmethod
    def validate_level_type_name(name):
        if not name:
            raise ValidationError("Level type name is required!")
        if len(name) > 60:
            raise ValidationError("Level type name should not be greater than 60 characters!")
        elif isinstance(name, int):
            raise ValidationError("Level type name cannot be an integer!")

            raise ValidationError("Level type name cannot be an integer!")

    @staticmethod
    def validate_level_name(name):
        if not name:
            raise ValidationError("Level name is required!")
        if len(name) > 60:
            raise ValidationError("Level name should not be greater than 60 characters!")
        elif isinstance(name, int):
            raise ValidationError("Level name cannot be an integer!")

            raise ValidationError("Level name cannot be an integer!")

    @staticmethod
    def validate_requirement_type_name(name):
        if not name:
            raise ValidationError("Requirement type name is required!")
        if len(name) > 60:
            raise ValidationError("Requirement type name should not be greater than 60 characters!")
        elif isinstance(name, int):
            raise ValidationError("Requirement type name cannot be an integer!")

            raise ValidationError("Requirement type name cannot be an integer!")

    @staticmethod
    def validate_requirement_name(name):
        if not name:
            raise ValidationError("Requirement name is required!")
        if len(name) > 60:
            raise ValidationError("Requirement name should not be greater than 60 characters!")
        elif isinstance(name, int):
            raise ValidationError("Requirement name cannot be an integer!")

            raise ValidationError("Requirement name cannot be an integer!")

    @staticmethod
    def validate_program_type_name(name):
        if not name:
            raise ValidationError("Program type name is required!")
        if len(name) > 60:
            raise ValidationError("Program type name should not be greater than 60 characters!")
        elif isinstance(name, int):
            raise ValidationError("Program type name cannot be an integer!")

            raise ValidationError("Program type name cannot be an integer!")
    
    @staticmethod
    def validate_module_name(name):
        if not name:
            raise ValidationError("Module name is required!")
        if len(name) > 60:
            raise ValidationError("Module name should not be greater than 60 characters!")
        elif isinstance(name, int):
            raise ValidationError("Module name cannot be an integer!")

            raise ValidationError("Module name cannot be an integer!")

    @staticmethod
    def validate_lesson_name(name):
        if not name:
            raise ValidationError("Lesson name is required!")
        if len(name) > 60:
            raise ValidationError("Lesson name should not be greater than 60 characters!")
        elif isinstance(name, int):
            raise ValidationError("Lesson name cannot be an integer!")

            raise ValidationError("Lesson name cannot be an integer!")

    @staticmethod
    def validate_installment_type_name(name):
        if not name:
            raise ValidationError("Installment type name is required!")
        if len(name) > 60:
            raise ValidationError("Installment type name should not be greater than 60 characters!")
        elif isinstance(name, int):
            raise ValidationError("Installment type name cannot be an integer!")

            raise ValidationError("Installment type name cannot be an integer!")
        
    @staticmethod
    def validate_fee_type_name(name):
        if not name:
            raise ValidationError("Fee type name is required!")
        if len(name) > 60:
            raise ValidationError("Fee type name should not be greater than 60 characters!")
        elif isinstance(name, int):
            raise ValidationError("Fee type name cannot be an integer!")

            raise ValidationError("Fee type name cannot be an integer!")
