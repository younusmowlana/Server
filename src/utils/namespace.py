class NameSpace:
    # manage schemas
    ABOUT_US_SCHEMA = "about_us"
    ABOUT_US_B_SCHEMA = "about_us_b"
    CHAT_SCHEMA = "chat"
    ANNOUNCEMENT_SCHEMA = "announcement"
    ATTENDANCE_SCHEMA = "attendance"
    ORGANIZATION_SCHEMA = "attribute"
    LOGS_SCHEMA = "logs"
    CALENDAR_SCHEMA = "calendar"
    EMAIL_TEMPLATE_SCHEMA = "email_settings"
    ENROLLMENT_SCHEMA = "enrollment"
    ENROLLMENT_B_SCHEMA = "enrollment_b"
    FEEDBACK_SCHEMA = "feedback"
    H_TREE_SCHEMA = "h_tree"
    LMS_SCHEMA = "lms"
    EDF_LMS_SCHEMA = "edf_lms"
    VIDEO_STREAMING_SCHEMA = "video_streaming"
    MARK_SHEET_SCHEMA = "mark_sheet"
    PAPER_SCHEMA = "paper"
    PAYMENT_SCHEMA = "payment"
    PROGRESS_CATCHUP_SCHEMA = "progress_catchup"
    QUIZ_SCHEMA = "quiz"
    REGISTRATION_SCHEMA = "registration"
    REGISTRATION_B = "registration_b"
    REGISTRATION_C = "registration_c"
    REGISTRATION_B_STAFF = "registration_b_staff"
    SETTINGS_SCHEMA = "settings"
    SUBSCRIPTION_SCHEMA = "subscription"
    EXAM_TRANSACTION_SCHEMA = "subscription"
    ASSESSMENT_SUBSCRIPTION_SCHEMA = "assessment_subscription"
    PUBLIC_SCHEMA = "public"
    SEC_SCHEMA = "sec"
    TEACHER_PAYMENT_SCHEMA = "teacher_payment"
    EVALUATE_A = "evaluate_a"
    EVALUATE_B = "evaluate_b"
    CRM = "crm"
    ZOOM_MEETING_SCHEMA = "zoom_meeting"
    CONFIG_SCHEMA = "config"
    ACADEMIC_SCHEMA = "edf_academic"
    STUDENT_FINANCE_SCHEMA = "edf_stu_fin"
    FEE_SCHEMA = "edf_fee"

    # aboutUsModel
    ABOUT_US_TABLE = "about_us"
    ABOUTUS_ID = "id"
    ABOUTUS_TEXT = "text"
    
    # aboutUsModel_b
    ABOUT_US_TABLE_B = "about_us"

    # chatModel
    CHAT_TABLE = "chat"
    CHATPRI_ID = "id"
    CHAT_ID = "chatId"

    # attendanceModel
    ATTENDANCE_TABLE = "attendance"
    ATTENDANCE_ID = "id"
    ATTENDANCE_STUDENT_ID = "stu_id"
    ATTENDANCE_DESCRIPTION = "atten_description"
    ATTENDANCE_DATE = "atten_date"
    ATTENDANCE_STATUS = "status"
    CREATE_USER_ID = "create_user_id"
    CREATE_USER_TABLE_ID = "create_user_table_id"
    DUE_DATE = "due_date"
    
    # teacherPaymentModel
    TEACHER_PAYMENT_TABLE = "teacher_payment"
    TEACHER_PAYMENT_ID = "id"
    TEACHER_ID = "user_id"
    TEACHER_PAYMENT_TABLE_ID = "user_table_id"
    TEACHER_PAYMENT_NOTE = "note"
    FIXED_AMOUNT = "fixed_amount"
    HOURLY_RATE = "hourly_rate"
    TOTAL_PAYABLE = "total_payable"
    DUE_AMOUNT = "due_amount"
    
    # HoursModel
    HOURS_TABLE = "hours_table"
    HOUR_ID = "id"
    TEACHER_PAYMENT_ID_FK = "teacher_payment_id"
    HOUR_DESCRIPTION = "description"
    HOURS = "hours"
    HOUR_STATUS = "status"
    
    # PaymentModel
    TEACHER_PAYMENT_RECORD_TABLE = "payment_table"
    PAYMENT_ID = "id"
    PAYMENT_DESCRIPTION = "description"
    PAYMENT_AMOUNT = "amount"

    PROMOCODE_TABLE = "promo_code"
    PROMO_ID = "id"
    PROMO_CODE = "promo_code"
    PROMO_CODE_DESCRIPTION = "description"
    PROMO_TYPE = "promo_type"
    PROMO_VALUE= "promo_value"
    USAGE_PER_PERSON= "usage_per_person"
    OVERALL_USAGE_LIMIT= "overall_usage_limit"
    PROMO_CODE_TYPES = ['amount','percentage']
    
    PROMOCODE_GRADE_TABLE = "promo_code_grade"
    PROMO_GRADE_ID = "id"
    PROMO_TABLE_GRADE_ID = "grade_id"
    PROMO_TABLE_PROMO_ID = "promo_id"

    PROMOCODE_CREDIT_PACKAGE_TABLE = "promo_code_credit_package"
    PROMO_CREDIT_PACKAGE_ID = "id"
    PROMO_TABLE_CREDIT_PACKAGE_ID = "credit_package_id"
    
    PROMOCODE_USAGE_TABLE = "promo_code_usage"
    USAGE_ID = "id"
    USAGE_PROMO_ID = "usage_promo_id"
    PROMO_USED_USER_ID = "promo_used_user_id"
    
    IS_PROMO_APPLIED ="is_promo_applied"

    # announcementModel
    ANNOUNCEMENT_TABLE = "announcement"
    ANNOUNCEMENT_ID = "announcement_id"
    ANNOUNCEMENT_TITLE = "announcement_title"
    ANNOUNCEMENT_BODY = "announcement_body"
    ANNOUNCEMENT_TOPIC = "announcement_topic"
    ANNOUNCEMENT_TOPIC_ID = "announcement_topic_id"
    SCHEDULED_ON = "scheduled_on"

    # notificationModel
    NOTIFICATION_TABLE = "notification"
    NOTIFICATION_ID = "notification_id"
    NOTIFICATION_SEND_USER_ID = "send_user_id"
    NOTIFICATION_SEND_USER_TABLE_ID = "send_user_table_id"

    # organizationModel
    ORGANIZATION_TABLE = "organization"
    ORGANIZATION_ID = "organization_id"
    ORGANIZATION_NAME = "name"
    ORGANIZATION_EMAIL = "email"
    ORGANIZATION_PHONE = "phone_number"
    ORGANIZATION_NODE_MID = "node_mid"
    ORG_CODE = "org_code"

    # logModel
    LOGS_TABLE = "log"
    LOG_ID = "log_id"
    LOG_NODE_ID = "node_id"
    LOG_FORM_LIST_ID = "form_list_id"
    LOG_USER_ID = "user_id"
    LOG_USER_TABLE_ID = "user_table_id"
    LOG_CREATE_USER_ID = "create_user_id"
    LOG_CREATE_USER_TABLE_ID = "create_user_table_id"
    LOG_ENTRY_DATE = "entry_date"
    LOG_ENTRY_TIME = "entry_time"
    LOG_TEXT = "log_text"

    # calendarModel
    CALENDAR_MODEL = "Calendar"
    CALENDAR_TABLE = "calendar"
    CALENDAR_ENTRY_ID = "entry_id"
    CALENDAR_NODE_MID = "node_mid"
    CALENDAR_EVENT_PRIORITY = "event_priority"
    CALENDAR_EVENT_TITLE = "event_title"
    CALENDAR_EVENT_DESCRIPTION = "event_description"
    CALENDAR_EVENT_START_DATE = "event_start_date"
    CALENDAR_EVENT_END_DATE = "event_end_date"
    CALENDAR_EVENT_START_TIME = "event_start_time"
    CALENDAR_EVENT_END_TIME = "event_end_time"
    CALENDAR_EVENT_TYPE_ID = "cal_event_type_id"
    
    # meeting model
    MEETING_MODEL = "Meetings"
    MEETING_TABLE = "meetings"
    MEETING_GRAPH_MEETING_ID = "graphmeetingid"
    MEETING_JOIN_URL = "joinurl"
    MEETING_START_DATE_TIME= "startdatetime"
    MEETING_START_END_TIME= "enddatetime"
    MEETING_TIME_ZONE= "timezone"
    MEETING_SUBJECT= "subject"
    MEETING_NODE_MID= "node_mid"
    ZOOM_MEETING_ID = "zoommeetingid"
    DURATION = "duration"
    MEETING_PASSWORD = "password"
    MEETING_FORM_LIST_ID = 45
    MEETING_DESCRIPTION = "description"

    # emailTemplateModel
    EMAIL_TEMPLATE_MODEL = "emailTemplateModel"
    EMAIL_TEMPLATE_TABLE = "email_template"
    EMAIL_TEMPLATE_TEMPLATE_NAME = "template_name"
    EMAIL_TEMPLATE_SUBJECT = "subject"
    EMAIL_TEMPLATE_HTML_CONTENT = "html_content"

    # studentEnrollmentModel
    STUDENTENROLLMENT_MODEL = "studentEnrollmentModel"
    STUDENTENROLLMENT_TABLE = "student_enrollment"
    TEACHERENROLLMRNT_TABLE = "teacher_enrollment"
    STUDENTENROLLMENT_ID = "enrollment_id"
    TEACHERENROLLMENT_ID = "enrollment_id"
    STUDENTENROLLMENT_NODE_MID = "node_mid"
    TEACHERENROLLMENT_NODE_MID = "node_mid"
    CREATE_USER_ID = "create_user_id"
    ENROLL_USER_ID = "enroll_user_id"
    CREATE_USER_TABLE_ID = "create_user_table_id"
    ENROLL_START_DATE = "enroll_start_date"
    ENROLLMENT_STATUS_ID = "enrollment_status_id"
    REGISTRATION_ID = "registration_id"

    # feedbackModel
    FEEDBACK_MODEL = "Feedback"
    FEEDBACK_TABLE = "feedback"
    FEEDBACK_FEEDBACK_ID = "feedback_id"
    FEEDBACK_NODE_MID = "node_mid"
    FEEDBACK_FEEDBACK_TEXT = "feedback_text"
    FEEDBACK_RATING = "rating"
    FEEDBACK_CREATE_USER_ID = "create_user_id"
    FEEDBACK_CREATE_USER_TABLE_ID = "create_user_table_id"
    FEEDBACK_USER_ID = "user_id"
    FEEDBACK_USER_TABLE_ID = "user_table_id"
    FEEDBACK_CREATED_ON = "created_on"

    # formListModel
    FORM_LIST_TABLE = "form_list"
    FORM_LIST_ID = "form_list_id"
    FORM_LIST_FORM_CODE = "form_code"
    FORM_LIST_FORM_TYPE = "form_type"
    FORM_LIST_TITLE = "title"
    FORM_LIST_URL = "url"
    FORM_LIST_MAIN_TABLE_ID = "main_table_id"
    FORM_LIST_STATUS_ID = "status_id"
    FORM_LIST_FLAG_USER_AVAILABILITY = "flg_user_availability"
    FORM_LIST_FLAG_LINK_FORM = "flg_link_form"
    
    
    # crmFieldModel
    FIELD_ID = "field_id"
    FLG_MANAGE = "flg_manage"
    FLG_RECORD = "flg_record"
    FLG_TYPE = "flg_type"
    FLG_NOTNULL = "flg_notnull"
    FIELD_LIST_TITLE = "title"
    FLG_SEARCH = "flg_search"
    
    #crmFilterMainModel
    TITLE_TEXT = "title_text"
    NOTE_TEXT = "note_text"
    FILTER_MAIN_STATUS = "status"
    FILTER_MAIN_DISPLAY_ORDER = "display_order"
    
    #crmListitemsModel
    LIST_ITEM = "list_item"

    # nodeFormMapModel
    NODE_FORM_MAP_MODEL = "NodeFormMap"
    NODE_FORM_MAP_TABLE = "node_form_map"
    NODE_FORM_MAP_ID = "node_form_map_id"
    NODE_FORM_MAP_NODE_MID = "node_mid"
    NODE_FORM_MAP_FORM_LIST_ID = "form_list_id"
    NODE_FORM_MAP_FORM_LIST_TYPE_ID = "form_list_type_id"
    NODE_FORM_MAP_USER_ACCESS_NODE_MID = "user_access_node_mid"
    NODE_FORM_MAP_USER_ACCESS_TABLE_ID = "user_access_table_id"
    NODE_FORM_MAP_USER_ACCESS_USER_ID = "user_access_user_id"
    NODE_FORM_MAP_ROLE_GROUP_ID = "role_group_id"
    NODE_FORM_MAP_FLAG_OWNER_RESTRICTION_ON_RECORD = "flg_owner_restriction_onrecord"
    NODE_FORM_MAP_FLAG_OWNER_RESTRICTION_ON_LIST = "flg_owner_restriction_onlist"
    NODE_FORM_MAP_FORM_DISPLAY_ORDER = "form_display_order"
    NODE_FORM_MAP_FLAG_FORM_DISPLAY_PRIORITY = "flg_form_display_priority"
    NODE_FORM_MAP_FORM_DISPLAY_TITLE = "form_display_title"
    NODE_FORM_MAP_NOTE = "note"
    NODE_FORM_MAP_START_FROM_THIS_NODE = "start_from_this_node"

    # treeMainModel
    TREE_MAIN_TABLE = "tree_main"
    TREE_MAIN_NEW_TABLE = "tree_main_new"
    TREE_MAIN_MID = "mid"
    TREE_MAIN_NODE_ID = "node_id"
    TREE_MAIN_MCODE = "mcode"
    TREE_MAIN_PID = "pid"
    TREE_MAIN_LEVEL_ID = "level_id"
    TREE_MAIN_DISPLAY_ORDER = "display_order"
    TREE_MAIN_GROUP_TITLE = "group_title"
    TREE_MAIN_TITLE = "title"
    TREE_MAIN_FLAG_NODE_HIDE = "flg_node_hide"
    TREE_MAIN_USER_ROLE_GROUP_ID = "user_role_group_id"
    TREE_MAIN_GROUP_ID = "node_group_hierarchy_id"
    TREE_MAIN_REFERENCE_ID = "ref_id"
    DESCRIPTION= "description"
    HIDE_DESCRIPTION = "hide_description"

    # formListTypeModel
    FORM_LIST_TYPE_TABLE = "form_list_type"
    FORM_LIST_TYPE_ID = "form_list_id"
    FORM_LIST_TYPE_DESCRIPTION = "type_desc"

    # fromTypeModel
    FORM_TYPE_TABLE = "form_type"
    FORM_TYPE_ID = "form_type_id"
    FORM_TYPE_NAME = "name"

    # nodeFormMapNoteModel
    NODE_FORM_MAP_NOTE_TABLE = "node_form_map_note"
    NODE_FORM_MAP_NOTE_ID = "node_form_map_note_id"
    NODE_FORM_MAP_NOTE_NODE_MID = "node_mid"
    NODE_FORM_MAP_FORM_LIST_ID = "form_list_id"
    NODE_FORM_MAP_NOTE = "note"

    # statusListModel
    STATUS_LIST_TABLE = "status_list"
    STATUS_LIST_ID = "status_list_id"
    STATUS_LIST_STATUS_ID = "status_id"
    STATUS_LIST_STATUS_DESCRIPTION = "status_desc"

    # lms
    DOCUMENT_TABLE = "documents"
    CONTENT_TABLE = "content"
    VIDEO_TABLE = "videos"
    VIDEO_PROGRESS_TABLE = "video_progress"
    DOCUMENT_TOPIC_TABLE = "documents_topic"
    VIDEO_TOPIC_TABLE = "video_topic"
    DOCUMENT_STUDENT_TABLE = "documents_student"
    DOCUMENT_ID = "document_id"
    DOCUMENT_NAME = "document_name"
    DOCUMENT_CONTENT = "document_content"
    DOCUMENT_TYPE = "document_type"
    DOCUMENT_NODE_ID = "node_id"
    DOCUMENT_CONTAINER_ID = "container_id"
    DOCUMENT_BLOB_URL = "document_blob_url"
    DOCUMENT_BLOB_NAME = "document_blob_name"
    DOCUMENT_USER_ID = "user_id"
    DOCUMENT_USER_TABLE_ID = "user_table_id"
    DOCUMENT_CREATE_USER_ID = "create_user_id"
    DOCUMENT_CREATE_USER_TABLE_ID = "create_user_table_id"
    DOCUMENT_TOPIC_ID = "topic_id"
    DOCUMENT_TOPIC_NAME = "topic_name"
    DOCUMENT_TOPIC_DESCRIPTION = "topic_description"
    
    CONTENT_ID = "content_id"
    TOPIC_ID = "topic_id"
    
    # videoModel
    VIDEO_ID = "video_id"
    VIDEO_NAME = "video_name"
    VIDEO_TYPE = "video_type"
    VIDEO_NODE_ID = "node_id"
    VIDEO_CONTAINER_ID = "container_id"
    VIDEO_USER_ID = "user_id"
    VIDEO_USER_TABLE_ID = "user_table_id"   
    VIDEO_CREATE_USER_ID = "create_user_id"
    VIDEO_CREATE_USER_TABLE_ID = "create_user_table_id"
    VIDEO_TOPIC_ID = "topic_id"
    VIDEO_TOPIC_NAME = "topic_name"
    VIDEO_TOPIC_DESCRIPTION = "topic_description"
    VIDEO_DURATION = "duration"  # in seconds
    VIDEO_SIZE_MB = "size_mb"  # size in megabytes
    
    # videoProgressModel
    VIDEO_WATCHED_DURATION = "watched_duration"  # in seconds
    VIDEO_TOTAL_DURATION = "total_duration"  # in seconds
    VIDEO_LAST_WATCHED_AT = "last_watched_at"
    VIDEO_IS_COMPLETED = "is_completed"
    

    # deadlineModel
    DEADLINE_ID = "deadline_id"
    DEADLINE_NODE_ID = "node_id"
    DEADLINE_TABLE = "deadline"

    # marksModel
    MARKS_TABLE = "marks"
    MARKS_ID = ("id",)
    MARKS_SUB_ID = "subject_id"
    MARKS_TYPE_ID = "title_id"
    MARKS = "marks"
    COMMENT = "comment"
    RESULT = "result"

    # reportTitleModel
    REPORT_TITLE = "report_title"
    TITLE = "title"
    REPORT_TITLE_ID_TYPE = "id"
    SECTION_TITLE = "section_title"

    # subjectModel
    REPORT_SUBJECT_TABLE = "subject"
    REPORT_SUB_ID = "id"
    REPORT_SUBJECT_CODE = "subject_code"
    REPORT_SUBJECT_NAME = "subject_name"
    REPORT_CREDITS = "credits"
    
    #itemModel
    ITEM_TABLE = "item"
    ITEM_NAME = "item_name"
    ITEM_ID = "item_id"
    
    #formModel
    FORM_TABLE = "form"
    FORM_SETUP_ID = "form_setup_id"
    ITEM_NAME = "item_name"
    
    #formViewModel
    FORM_VIEW_TABLE = "form_view"
    RECORD_ID = "record_id"

    
    #formMappingModel
    FORM_MAPPING_TABLE = "form_mapping"
    FORM_ID = "form_id"
    ITEM_DISPLAY_ORDER = "item_display_order"
    FORM_DESCRIPTION = "description"
    FORMS = "forms"
    DELETED_ITEM_IDS = "deleted_item_ids"
    DELETED_CHOICE_IDS = "deleted_choice_ids"
    
    #choiceModel
    CHOICE_TABLE = "choice"
    CHOICE_ID = "choice_id"
    CHOICE_DISPLAY_ORDER = "choice_display_order"
    CHOICE = "choice"
    WEIGHT = "weight"
    
    #choiceMapping 
    CHOICE_MAPPING_TABLE = "choice_mapping"

    #formUserItem
    FORM_USER_ITEM_TABLE = "form_user_item"
    SELECTED_CHOICE = "selected_choice"
    

    # teacherCommentModel
    COMMENT_TABLE = "teacher_comment"
    COMMENT_ID = "id"
    COMMENT_NAME = "comment"
    REPORT_TITLE_ID = "title_id"
    REPORT_ID = "report_id"

    # PaperModel
    PAPER_TABLE = "paper"
    PAPER_ID = "id"
    PAPER_ASSESS_ID = "assessment_id"
    PAPER_ASSESS_NAME = "assess_name"
    ATTEMPT_NO = "attempt_no"
    PAPER_CREDIT_PURCHASE_FLAG = "credit_purchase_flag"
    PAPER_NO_OF_CREDITS = "no_of_credits"
    PAPER_OVERRIDE_CREDIT = "override_credit"
    PAPER_AMOUNT_PURCHASE_FLAG = "amount_purchase_flag"
    PAPER_AMOUNT = "amount"
    PAPER_AMOUNT_CURRENCY_TYPE_ID = "amount_currency_type_id"
    PAPER_OVERRIDE_AMOUNT = "override_amount"

    # enrolledPaperModel
    ENROLLED_PAPER_TABLE = "enrolled_paper"
    ENROLLED_PAPER_ID = "assessment_id"
    ENROLLED_PAPER_NAME = "assess_name"
    ENROLL_USER_TABLE_ID = "enroll_user_table_id"
    PAPER_STATUS = "paper_status"
    ENROLLED_BY = "enrolled_by"

    # paymentModel
    PAYMENT_TABLE = "student_payment"
    PAYMENT_STUDENT_ID = "stu_id"
    PAYMENT = "payment"
    PAYMENT_DESCRIPTION = "description"
    RECIPT_CODE = "recipt_code"
    PAYMENT_METHOD_ID = "payment_method_id"
    MANUAL_RECEPT_CODE = "manual_recipt_code"
    PAYMENT_DATE = "payment_date"
    
    # paymentDocModel
    PAYMENT_DOCUMENT_MODEL = "paymentDocModel"
    PAYMENT_DOCUMENT_TABLE = "payment_doc"
    PAYMENT_DOCUMENT_ID = "id"
    PAYMENT_DOCUMENT_PAYMENT_ID = "payment_id"
    PAYMENT_DOCUMENT_BLOB_ID = "blob_id"
    PAYMENT_DOCUMENT_NAME = "name"

    # amountModel
    AMOUNT_TABLE = "amount"
    AMOUNT = "amount"

    # progressCatchupModel
    PROGRESS_CATCHUP_TABLE = "progress_catchup"
    PROGRESS_ID = "progress_id"
    PERCENTAGE = "percentage"
    DATE = "date"
    START_DATE = "start_date"
    END_DATE = "end_date"
    PREV_END_DATE = "prev_end_date"

    # quizModel
    QUIZ_TABLE = "quiz"
    QUIZ_ID = "id"
    QUIZ_ASSESS_ID = "assessment_id"
    QUIZ_ASSESS_NAME = "assess_name"

    # invitationModel
    STUDENT_INVITATION_MODEL = "invitation"
    INVITATION_TABLE = "invitation"
    INVITATION_ID = "invitation_id"
    CHILD_FIRST_NAME = "first_name"
    CHILD_LAST_NAME = "last_name"
    CHILD_EMAIL = "child_email"
    PARENT_EMAIL = "parent_email"
    PARENT_NUMBER = "parent_number"
    PARENT_PHONE_NUMBER = "phone_number"
    PARENT_INV_FIRST_NAME = "parent_fname"
    PARENT_INV_LAST_NAME = "parent_lname"
    INVITATION_STATUS = "invitation_status"
    INVTATION_CREATED_ON = "created_on"
    INVITATION_HANDLER_ID = "handler_id"
    INVITATION_HANDLER_TABLE_ID = "handler_table_id"
    ENTRY_ID = "entry_id"
    ENTRY_DATE = "entry_date"
    RECORD_TYPE = "record_type"
    REFERENCE_ID = "reference_id"
    RECORD_STATUS = "record_status"
    RECORD_OWNER = "record_owner"
    REQUEST_STATUS = "request_status"
    ENTRY_OWNER = "entry_owner"
    USER_STATUS = "user_status"
    SHOW_USER = "show_user"
    LAST_LOGIN = "last_login"
    ABOUT = "about"
    RECORD_STATUS_TYPES = ["Pending", "Completed", "Expired"]
    REQUEST_STATUS_TYPES = ["Pending", "Approved", "Rejected"]
    RECORD_TYPES = ["student", "parent"]
    ENTRY_ID_PARENT = "entry_id_parent"
    ENTRY_ID_STUDENT = "entry_id_student"
    REGISTRATION_TYPE = "registration_type"
    REGISTRATION_MODE = "reg_mode"
    STUDENT_RECORD_STATUS = "student_record_status"
    STUDENT_REQUEST_STATUS = "student_request_status"
    PARENT_RECORD_STATUS = "parent_record_status"
    PARENT_REQUEST_STATUS = "parent_request_status"
    SINGLE_STUDENT_RECORD_STATUS = "single_student_record_status"
    SINGLE_STUDENT_REQUEST_STATUS = "single_student_request_status"
    SINGLE_PARENT_RECORD_STATUS = "single_parent_record_status"
    SINGLE_PARENT_REQUEST_STATUS = "single_parent_request_status"

    # userStagingModel
    USER_STAGING_TABLE = "user_staging"
    USER_STAGING_ID = "user_staging_id"
    EMAIL = "email"
    IS_EMAIL_VERIFIED = "is_email_verified"


    # preRegistrationModel
    PRE_REGISTRATION_TABLE = "pre_registration"
    STU_REGISTRATION_ID = "reg_id"
    STU_CHILD_EMAIL = "child_email"
    STU_PARENT_EMAIL = "parent_email"
    STU_CHILD_STATUS = "child_status"
    STU_PARENT_STATUS = "parent_status"

    # registrationLimitModel
    REGISTRATION_LIMIT_TABLE = "registration_limit"
    LIMIT_ID = "limit_id"
    LIMIT = "limit"
    
    # GroupLimitModel
    GROUP_LIMIT_TABLE = "group_limit"
    GROUP_LIMIT_ID = "group_limit_id"
    GROUP_LIMIT = "group_limit"

    # adminModel
    ADMIN_TABLE = "admin"
    ADMIN_FIRST_NAME = "first_name"
    ADMIN_LAST_NAME = "last_name"
    ADMIN_USER_NAME = "user_name"
    ADMIN_DOB = "dob"
    ADMIN_PHONE_NUMBER = "phone_number"
    ADMIN_ADDRESS_1 = "address_1"
    ADMIN_ADDRESS_2 = "address_2"
    ADMIN_POSTALCODE = "postalcode"
    ADMIN_CREATED_BY = "created_by"
    ADMIN_CREATED_ON = "created_on"
    PASSWORD = "password"

    # teacherModel
    TEACHER_TABLE = "teacher"
    TEACHER_FIRST_NAME = "first_name"
    TEACHER_LAST_NAME = "last_name"
    TEACHER_ROLE_CODE = "role_code"
    TEACHER_DOB = "dob"
    TEACHER_PHONE_NUMBER = "phone_number"
    TEACHER_ADDRESS_1 = "address_1"
    TEACHER_ADDRESS_2 = "address_2"
    TEACHER_POSTALCODE = "postalcode"
    TEACHER_CREATED_ON = "created_on"
    TEACHER_CREATED_BY = "created_by"

    # nonAcademicModel
    NONACADEMIC = "non_academic_staff"
    NONACADEMIC_FIRST_NAME = "first_name"
    NONACADEMIC_LAST_NAME = "last_name"
    NONACADEMIC_NIC = "nic"
    NONACADEMIC_EMAIL = "email"
    NONACADEMIC_PHONE_NUMBER = "mobile"
    NONACADEMIC_ADDRESS = "address"
    NONACADEMIC_NOTE = "note"
    NONACADEMIC_DESIGNATION_ID = "designation_id"
    NONACADEMIC_GENDER_ID = "gender_id"
    NONACADEMIC_CREATED_ON = "created_on"
    NONACADEMIC_CREATED_BY = "created_by"

    # parentModel
    PARENT_TABLE = "parent"
    PARENT_FIRST_NAME = "first_name"
    PARENT_LAST_NAME = "last_name"
    PARENT_DOB = "dob"
    PARENT_PHONE_NUMBER = "phone_number"
    PARENT_ADDRESS_1 = "address_1"
    PARENT_ADDRESS_2 = "address_2"
    PARENT_POSTALCODE = "postalcode"
    PARENT_CREATED_ON = "created_on"
    PARENT_CREATED_BY = "created_by"
    PARENT_NAME = "parent_name"

    # parentGroupModel
    PARENT_GROUP_TABLE = "parent_group"
    USER_LIST = "user_list"
    PARENT_GROUP_ID = "parent_group_id"

    # parentGroupLinkModel
    PARENT_GROUP_LINK_TABLE = "parent_group_link"
    RELATION_TYPES = ["Parent", "Guardian"]
    RELATION_TYPE = "relation_type"
    PARENT_GROUP_ID_OF_PARENT = "parent_group_id_of_parent"
    PARENT_GROUP_ID_OF_STUDENT = "parent_group_id_of_student"

    # studentModel
    STUDENT_TABLE = "student"
    CGC_STUDENT_TABLE = "cgc_student"
    STU_ID = "stu_id"
    STUDENT_FIRST_NAME = "first_name"
    STUDENT_LAST_NAME = "last_name"
    STUDENT_MIDDLE_NAME = "middle_name"
    ID_TYPE = "id_type"
    STUDENT_DOB = "dob"
    STUDENT_PHONE_NUMBER = "phone_number"
    STUDENT_ADDRESS_1 = "address_1"
    STUDENT_ADDRESS_2 = "address_2"
    STUDENT_POSTALCODE = "postalcode"
    STUDENT_CREATED_ON = "created_on"
    HAS_PARENT = "has_parent"

    # studentAddressModel
    STUDENT_ADDRESS_TABLE = "student_address"
    STUDENT_ADDRESS_ID = "student_address_id"
    STUDENT_ADDRESS_STUDENT_ID = "student_id"
    STUDENT_ADDRESS_STATUS = "status"


    # studentQualificationsModel
    STUDENT_QUALIFICATIONS_TABLE = "student_qualifications"
    STUDENT_QUALIFICATIONS_ID = "student_qualifications_id"
    STUDENT_QUALIFICATIONS_STUDENT_ID = "student_id"
    STUDENT_QUALIFICATIONS_TYPE = "qualification_type"
    STUDENT_QUALIFICATIONS_INSTITUTION = "institution"
    STUDENT_QUALIFICATIONS_FIELD = "field"
    STUDENT_QUALIFICATIONS_YEAR = "year"
    STUDENT_QUALIFICATIONS_GRADE = "grade"

    # studentQualificationsModel
    STUDENT_QUALIFICATION_ACHIEVEMENTS_TABLE = "student_qualification_achievements"
    STUDENT_QUALIFICATION_ACHIEVEMENTS_ID = "student_qualification_achievement_id"
    STUDENT_QUALIFICATION_ACHIEVEMENTS_STUDENT_ID = "student_id"
    STUDENT_QUALIFICATION_ACHIEVEMENTS_TYPE_ID = "student_qualifications_id"
    STUDENT_QUALIFICATION_ACHIEVEMENTS_NOTE = "qualification_note"

    # studentQualificationsModel
    STUDENT_QUALIFICATION_SUBJECTS_TABLE = "student_qualification_subjects"
    STUDENT_QUALIFICATION_SUBJECTS_ID = "student_qualification_subject_id"
    STUDENT_QUALIFICATION_SUBJECTS_QUALIFICATION_ID = "student_qualifications_id"
    STUDENT_QUALIFICATION_SUBJECT = "subject"
    STUDENT_QUALIFICATION_SUBJECT_GRADE = "grade"

    # studentWorkExpModel
    STUDENT_WORK_EXP_TABLE = "student_work_experience"
    STUDENT_WORK_EXP_ID = "student_work_exp_id"
    STUDENT_WORK_EXP_STUDENT_ID = "student_id"
    STUDENT_WORK_EXP_ORGANIZATION = "work_organization"
    STUDENT_WORK_EXP_DESCRIPTION = "description"
    STUDENT_WORK_EXP_POSITION = "work_position"
    STUDENT_WORK_EXP_START_DATE = "work_start_date"
    STUDENT_WORK_EXP_END_DATE = "work_end_date"
    STUDENT_WORK_EXP_CURRENTLY_WORKING = "currently_working"

    # studentUploadsModel
    STUDENT_UPLOADS_TABLE = "student_uploads"
    STUDENT_UPLOADS_ID = "student_uploads_id"
    STUDENT_UPLOADS_STUDENT_ID = "student_id"
    STUDENT_UPLOADS_DOCUMENT_TYPE = "document_type"

    # studentUploadFilesModel
    STUDENT_UPLOAD_FILES_TABLE = "student_upload_files"
    STUDENT_UPLOAD_FILE_ID = "student_upload_file_id"
    STUDENT_UPLOAD_FILE_UPLOAD_ID = "upload_id"
    STUDENT_UPLOAD_FILE_CONTAINER_ID = "container_id"
    STUDENT_UPLOAD_FILE_NAME = "file_name"
    STUDENT_UPLOAD_FILE_SIZE = "file_size"


    # registration schema common usage
    TITLE_ID = "title_id"
    GENDER_ID = "gender_id"
    IDTYPE = "idType"
    CITY_ID = "city_id"
    PROVINCE_ID = "province_id"
    COUNTRY_ID = "country_id"
    STATUS_ID = "status_id"
    NIC = "nic"
    IDVALUE = "idValue"
    EMAIL = "email"
    EMPLOYEE_TYPE = "employee_type"
    GRADE = "grade"
    MEDIUM = "medium"
    SCHOOL = "school"

    # cityModel
    CITY_MODEL = "cityModel"
    CITY_TABLE = "city"
    CITY_ID = "city_id"
    CITY_NAME = "name"
    CITY_DESCRIPTION = "description"
    
    
    #employment 
    EMPLOYMENT_TYPE_TABLE = "employment_type"
    EMPLOYMENT_TYPE = "employment_type"
    EMPLOYMENT_CODE = "employment_code"
    
    #enrollmentstatus
    ENROLLMENT_STATUS_TABLE = "enrollment_status"
    
    
    
    
    #mode_of_employement
    MODE_OF_EMPLOYMENT_TABLE = "mode_of_employment"
    MODE_ID = "mode_id"
    
    #higherEducationalQualification
    HIGHER_EDUCATIONAL_QUALIFICATION_TABLE = "higher_educational_qualification"

    # countryModel
    COUNTRY_MODEL = "countryModel"
    COUNTRY_TABLE = "country"
    COUNTRY_ID = "country_id"
    COUNTRY_NAME = "name"
    COUNTRY_DESCRIPTION = "description"

    # addressTypeModel
    ADDRESS_TYPE_MODEL = "addressTypeModel"
    ADDRESS_TYPE_TABLE = "address_type"
    ADDRESS_TYPE_ID = "address_type_id"
    ADDRESS_TYPE_NAME = "name"
    ADDRESS_TYPE_DESCRIPTION = "description"

    # qualificationTypesModel
    QUALIFICATION_TYPE_MODEL = "qualificationTypeModel"
    QUALIFICATION_TYPE_TABLE = "qualification_type"
    QUALIFICATION_TYPE_ID = "qualification_type_id"
    QUALIFICATION_TYPE_NAME = "name"
    QUALIFICATION_TYPE_DESCRIPTION = "description"

    # documentTypesModel
    DOCUMENT_TYPE_MODEL = "documentTypeModel"
    DOCUMENT_TYPE_TABLE = "document_type"
    DOCUMENT_TYPE_ID = "document_type_id"
    DOCUMENT_TYPE_NAME = "name"
    DOCUMENT_TYPE_DESCRIPTION = "description"

    # idTypesModel
    ID_TYPE_MODEL = "idTypeModel"
    ID_TYPE_TABLE = "id_type"
    ID_TYPE_ID = "id_type_id"
    ID_TYPE_NAME = "name"
    ID_TYPE_DESCRIPTION = "description"

    # nationalityTypesModel
    NATIONALITY_TYPE_MODEL = "nationalityTypeModel"
    NATIONALITY_TYPE_TABLE = "nationality_type"
    NATIONALITY_TYPE_ID = "nationality_type_id"
    NATIONALITY_TYPE_NAME = "name"
    NATIONALITY_TYPE_DESCRIPTION = "description"

    # genderModel
    GENDER_MODEL = "genderModel"
    GENDER_TABLE = "gender"
    GENDER_ID = "gender_id"
    GENDER_NAME = "name"
    GENDER_DESCRIPTION = "description"

    # genderModel
    DESIGNATION_TABLE = "designation"
    DESIGNATION_ID = "designation_id"
    DESIGNATION_NAME = "name"

    # provinceModel
    PROVINCE_MODEL = "provinceModel"
    PROVINCE_TABLE = "province"
    PROVINCE_ID = "province_id"
    PROVINCE_NAME = "name"
    PROVINCE_DESCRIPTION = "description"

    # requestExpirationModel
    REQUEST_EXPIRATION_TABLE = "request_expiration"
    EXPIRATION_ID = "expiration_id"
    EXPIRATION_HOURS = "expiration_hours"

    # statusModel
    STATUS_MODEL = "statusModel"
    STATUS_TABLE = "status"
    STATUS_ID = "status_id"
    STATUS_NAME = "name"
    STATUS_DESCRIPTION = "description"

    # statusTypeModel
    STATUS_TYPE_MODEL = "statusTypeModel"
    STATUS_TYPE_TABLE = "status_type"
    STATUS_TYPE_NAME = "name"
    STATUS_TYPE_DESCRIPTION = "description"
    STATUS_TYPE_ID = "type_id"

    # studentAddressTypeModel
    STUDENT_ADDRESS_TYPE_MODEL = "studentAddressTypeModel"
    STUDENT_ADDRESS_TYPE_TABLE = "student_address_type"
    STUDENT_ADDRESS_TYPE_ID = "student_address_type_id"
    STUDENT_ADDRESS_TYPE_NAME = "name"
    STUDENT_ADDRESS_TYPE_DESCRIPTION = "description"
    STUDENT_ADDRESS_TYPE_DISPLAY_ORDER = "display_order"
    STUDENT_ADDRESS_TYPE_STATUS = "status"

    # titleModel
    TITLE_MODEL = "titleModel"
    TITLE_TABLE = "title"
    TITLE_ID = "title_id"
    TITLE_NAME = "name"
    TITLE_DESCRIPTION = "description"

    # calendarEventTypeModel
    CAL_EVENT_TYPE_MODEL = "calEventTypeModel"
    CAL_EVENT_TYPE_TABLE = "calendar_event_type"
    CAL_EVENT_TYPE_ID = "cal_event_type_id"
    CAL_EVENT_TYPE_NAME = "name"
    CAL_EVENT_TYPE_DESCRIPTION = "description"

    # paymentMethodModel
    PAYMENT_METHOD_MODEL = "paymentMethodModel"
    PAYMENT_METHOD_TABLE = "payment_method"
    PAYMENT_METHOD_ID = "payment_method_id"
    PAYMENT_METHOD_NAME = "name"
    PAYMENT_METHOD_DESCRIPTION = "description"
    PAYMENT_METHOD = "paymentMethod"

    # announcementTopicModel
    ANNOUNCEMENT_TOPIC_MODEL = "announcementTopicModel"
    ANNOUNCEMENT_TOPIC_TABLE = "announcement_topic"
    ANNOUNCEMENT_TOPIC_ID = "announcement_topic_id"
    ANNOUNCEMENT_TOPIC_NAME = "name"
    ANNOUNCEMENT_TOPIC_DESCRIPTION = "description"

    # discountModel
    DISCOUNT_MODEL = "discountModel"
    DISCOUNT_TABLE = "discount_method"
    DISCOUNT_ID = "discount_id"
    DISCOUNT = "discount"
    DISCOUNT_REASON = "reason"

    # gradeModel
    GRADE_MODEL = "gradeModel"
    GRADE_TABLE = "grade"
    GRADE_ID = "grade_id"
    GRADE = "grade"

    # authorModel
    AUTHOR_MODEL = "authorModel"
    AUTHOR_TABLE = "author"
    AUTHOR_ID = "author_id"
    AUTHOR = "author"
    AUTHOR_REFERENCE_ID = "ref_id"
    AUTHOR_SHOW_LOGO = "show_logo"
    AUTHOR_LOGO_CONTENT = "logo_content"

    # authorTypeModel
    AUTHOR_TYPE_MODEL = "authorTypeModel"
    AUTHOR_TYPE_TABLE = "author_type"
    AUTHOR_TYPE_ID = "author_type_id"
    AUTHOR_TYPE_NAME = "name"
    AUTHOR_TYPE_DESCRIPTION = "description"

    # chapterModel
    CHAPTER_MODEL = "chapterModel"
    CHAPTER_TABLE = "chapter"
    CHAPTER_ID = "chapter_id"
    CHAPTER = "chapter"

    # difficultyModel
    DIFFICULTY_MODEL = "difficultyModel"
    DIFFICULTY_TABLE = "difficulty"
    DIFFICULTY_ID = "difficulty_id"
    DIFFICULTY_TYPE = "difficulty_type"

    # languageModel
    LANGUAGE_MODEL = "languageModel"
    LANGUAGE_TABLE = "language"
    LANGUAGE_ID = "language_id"
    LANGUAGE = "language"

    # privilegeModel
    PRIVILEGE_MODEL = "privilegeModel"
    PRIVILEGE_TABLE = "privilege"
    PRIVILEGE_ID = "privilege_id"
    PRIVILEGE = "privilege"

    # subjectModel
    SUBJECT_MODEL = "subjectModel"
    SUBJECT_TABLE = "subject"
    SUBJECT_ID = "subject_id"
    SUBJECT = "subject"

    # termModel
    TERM_MODEL = "termModel"
    TERM_TABLE = "term"
    TERM_ID = "term_id"
    TERM = "term"

    # yearModel
    YEAR_MODEL = "yearModel"
    YEAR_TABLE = "year"
    YEAR_ID = "year_id"
    YEAR = "year"

    # nodeGroupModel
    NODE_GROUP_MODEL = "nodeGroupModel"
    NODE_GROUP_TABLE = "node_group"
    NODE_GROUP_ID = "group_id"
    NODE_GROUP_TITLE = "group_title"
    NODE_GROUP_ICON = "icon_name"
    NODE_GROUP_REFERENCE_TABLE_ID = "ref_table_id"

    # nodeGroupHierarchyModel
    NODE_GROUP_HIERARCHY_MODEL = "nodeGroupModel"
    NODE_GROUP_HIERARCHY_TABLE = "node_group_hierarchy"
    NODE_GROUP_HIERARCHY_ID = "node_group_hierarchy_id"
    NODE_GROUP_HIERARCHY_PARENT_GROUP_ID = "parent_group_id"
    NODE_GROUP_HIERARCHY_CHILD_GROUP_ID = "child_group_id"
    NODE_GROUP_HIERARCHY_DISPLAY_ORDER = "display_order"
    NODE_GROUP_HIERARCHY_STATUS_ID = "status_id"
    NODE_GROUP_HIERARCHY_CREATED_BY = "created_by"
    NODE_GROUP_MAP_LEVEL = "group_level"
    NODE_GROUP_MAP_ID = "node_group_map_id"

    # levelModel
    LEVEL_TABLE = "level"
    LEVEL_ID = "level_id"
    LEVEL_DEFINITION = "definition"
    LEVEL_DESCRIPTION = "description"
    LEVEL_NAME = "name"
    LEVEL = "level"

    # typeModel
    TYPE_TABLE = "type"
    TYPE_ID = "type_id"
    TYPE_NAME = "name"
    COM_BANK_TYPE_NAME = "type_name"
    TYPE_DESCRIPTION = "description"
    CURRENCY_TYPE = "currency_type"
    DISCOUNT_RATE = "discount_rate"

    # creditPackageModel
    CREDIT_PACKAGE_TABLE = "credit_package"
    CREDIT_PACKAGE_ID = "credit_package_id"
    CREDIT_PACKAGE_NAME = "name"
    COM_BANK_CREDIT_PACKAGE_NAME = "credit_package_name"
    CREDIT_PACKAGE_DESCRIPTION = "description"
    CURRENCY_TYPE = "currency_type"
    DISCOUNT_RATE = "discount_rate"
    PACKAGE_TYPE = "package_type"
    MINIMUM_PACKAGE_AMOUNT = "minimum_package_amount"
    CURRENCY_SYMBOL = "currency_symbol"
    CURRENCY_NAME = "currency_name"
    CREDIT_EXPIRY_DURATION = "credits_expiry_duration"
    CREDIT_EXPIRY_TYPE = "credits_expiry_type"


    # creditPackagePriceModel
    CREDIT_PACKAGE_PRICE_TABLE = "credit_package_price"
    CREDIT_PACKAGE_PRICE_ID = "credit_package_price_id"
    CREDITS = "credits"
    VALUE = "value"
    CURRENCY = "currency"

    # creditModel
    CREDIT_TABLE = "credit"
    CREDIT_ID = "credit_id"
    STATUS = "status"
    STREAM = "stream"
    PAID_AMOUNT = "paid_amount"
    USED_CREDTIS = "used_credits"
    TOTAL_CREDTIS = "total_credits"
    AVAILABLE_CREDTIS = "available_credits"
    CREDIT_LEVEL_DEFINITION = "levelDefinition"
    CREDIT_OWNER_PARENT_EMAIL = "credit_owner_parent_email"

    # examCreditModel
    EXAM_CREDIT_TABLE = "exam_credit"
    EXAM_CREDIT_ID = "exam_credit_id"
    STATUS = "status"
    PAID_AMOUNT = "paid_amount"
    USED_CREDTIS = "used_credits"
    TOTAL_CREDTIS = "total_credits"
    AVAILABLE_CREDTIS = "available_credits"
    CREDIT_LEVEL_DEFINITION = "levelDefinition"
    CREDIT_OWNER_PARENT_EMAIL = "credit_owner_parent_email"


    # creditCategoryModel
    CREDIT_CATEGORY_TABLE = "credit_category"
    CREDIT_CATEGORY_ID = "credit_category_id"
    CREDIT_CATEGORY_GRADE_ID = "grade_id"
    CREDIT_CATEGORY_SUBJECT_ID = "subject_id"
    CREDIT_CATEGORY_LANGUAGE_ID = "language_id"
    CREDIT_CATEGORY_EXAM_CATEGORY_ID = "exam_category_id"
    NO_OF_CREDTIS = "no_of_credits"
    PRICE_PER_CREDIT = "price"
    CREDIT_CATEGORY_STATUS = "status"
    PRICE_CURRENCY_TYPE_ID = "price_currency_type_id"
    CREDIT_CATEGORY_STATUS_TYPES = ["Active", "Expired"]

    # creditPriceModel
    CREDIT_PRICE_TABLE = "credit_price"
    ONE_CREDIT_PRICE = "one_credit_price"
    CREDIT_PRICE_CURRENCY_TYPE_ID = "currency_type_id"

    # purchaseMethodModel
    PURCHASE_METHOD_TABLE = "purchase_method"
    PURCHASE_METHOD_ID = "purchase_method_id"
    PURCHASE_METHOD_NAME = "name"
    PURCHASE_METHOD_DESCRIPTION = "description"

    # statusModel
    CREDIT_CATEGORY_STATUS_TABLE = "status"
    CREDIT_CATEGORY_STATUS_ID = "status_id"

    # currencyTypeModel
    CURRENCY_TYPE_TABLE = "currency_type"
    CURRENCY_TYPE_ID = "currency_type_id"
    CURRENCY_TYPE_NAME = "name"
    CURRENCY_TYPE_SYMBOL = "symbol"
    CURRENCY_SYMBOL = "currencySymbol"
    CURRENCY_ID = "currencyId"
    CURRENCY_NAME = "currencyName"

    # examCategoryModel
    EXAM_CATEGORY_TABLE = "exam_category"
    EXAM_CATEGORY_ID = "exam_category_id"
    EXAM_CATEGORY_NAME = "name"
    EXAM_CATEGORY_DESCRIPTION = "description"
    
    # levelGradeModel
    LEVEL_GRADE_TABLE = "level_grade"
    LEVEL_GRADE_ID = "level_grade_id"
    ASSESSMENT_GRADE_ID = "assessment_grade_id"

    # levelPriceModel
    LEVEL_PRICE_TABLE = "level_price"
    LEVEL_PRICE_ID = "level_price_id"
    CREDITS = "credits"
    VALUE = "value"
    CURRENCY = "currency"

    # transactionModel
    TRANSACTION_TABLE = "transaction"
    TRANSACTION_ID = "transaction_id"
    STATUS = "status"
    SUBSCRIBED_DATE = "subscribed_date"
    EXPIRATION_DATE = "expiration_date"
    CHECKOUT_SESSION_ID = "checkout_session_id"
    TYPE = "type"
    AMOUNT = "amount"
    PAID_BY = "paid_by"
    TRANSACTION = "transaction"
    TRANSACTION_CURRENCY_TYPE = "currencyType"
    TRANSACTION_LEVEL_PRICE = "levelPrice"
    PAYMENT_METHOD = "payment_method"
    ANNOUNCEMENT_TOPIC = "announcement_topic"
    TRANSACTION_REFERENCE_ID = "reference_id"
    UNIT_AMOUNT = "unit_amount"
    PRODUCT_DATA = "product_data"
    QUANTITY = "quantity"
    PRICE_DATA = "price_data"
    USER_CODE = "user_code"
    STUDENT = "student"
    MANUAL_ENROLLMENT_ID = "manual_enrollment_id"
    
    
     #crmModels
    X_TABLE_MAIN = "x_table_main"
    FIELD_LIST = "field_list"
    FILTER_MAIN = "filter_main"
    LIST_ITEMS = "list_items"

    # examTransactionModel
    EXAM_TRANSACTION_TABLE = "exam_transaction"
    EXAM_TRANSACTION_ID = "exam_transaction_id"
    EXAM_TRANSACTION_CURRENCY_ID = "currency_id"
    STATUS = "status"
    PURCHASED_DATE = "subscribed_date"
    EXPIRATION_DATE = "expiration_date"
    CHECKOUT_SESSION_ID = "checkout_session_id"
    TYPE = "type"
    AMOUNT = "amount"
    PAID_BY = "paid_by"
    TRANSACTION = "transaction"
    TRANSACTION_CURRENCY_TYPE = "currencyType"
    # TRANSACTION_LEVEL_PRICE = "levelPrice"
    PAYMENT_METHOD = "payment_method"
    ANNOUNCEMENT_TOPIC = "announcement_topic"
    TRANSACTION_REFERENCE_ID = "reference_id"
    UNIT_AMOUNT = "unit_amount"
    PRODUCT_DATA = "product_data"
    QUANTITY = "quantity"
    PRICE_DATA = "price_data"
    USER_CODE = "user_code"
    STUDENT = "student"

    # tableLogModel
    TABLE_LOG_TABLE = "table_log"
    TABLE_LOG_TABLE_ID = "table_id"
    TABLE_LOG_REFERENCE_ID = "ref_id"
    TABLE_LOG_TABLE_NAME = "table_name"
    TABLE_LOG_DISPLAY_NAME = "display_name"
    TABLE_LOG_TABLE_DESCRIPTION = "description"

    # tableDisplayFieldsModel
    TABLE_DISPLAY_FIELDS_TABLE = "table_display_fields"
    TABLE_DISPLAY_FIELD_ID = "table_display_field_id"
    TABLE_DISPLAY_FIELD_TABLE_ID = "tb_id"
    TABLE_DISPLAY_FIELD_DISPLAY_ORDER = "display_order"
    TABLE_DISPLAY_FIELD_NAME = "field_name"
    TABLE_DISPLAY_FIELD_NAME_DISPLAY = "field_name_display"

    # tableMapModel
    TABLE_MAP_TABLE = "table_map"
    TABLE_MAP_ID = "table_map_id"
    TABLE_MAP_TB1_ID = "tb1_id"
    TABLE_MAP_TB1_FIELD = "tb1_field"
    TABLE_MAP_TB2_ID = "tb2_id"
    TABLE_MAP_TB2_FIELD = "tb2_field"

    # privilegeListModel
    PRIVILEGE_LIST_TABLE = "privilege_list"
    PRIVILEGE_LIST_PRIV_ID = "priv_id"
    PRIVILEGE_LIST_PRIV_DESC = "priv_description"

    # permissions
    PERMISSIONS = "permissions"
    ROLE_PERMISSIONS = "rolePermissions"
    PERMISSION_SUPER_ADMIN_TABLE_ID = 1
    PERMISSION_ADMIN_TABLE_ID = 2
    PERMISSIONS_TEACHER_TABLE_ID = 3
    PERMISSIONS_STUDENT_TABLE_ID = 4
    
    #privilages
    PRIVILEGE_VIEW = "privilege_view"
    PRIVILEGE_ADD = "privilege_add"
    PRIVILEGE_EDIT = "privilege_edit"
    PRIVILEGE_DELETE = "privilege_delete"

    # roleGroupModel
    ROLE_GROUP_TABLE = "role_group"
    ROLE_GROUP_ID = "role_group_id"
    ROLE_GROUP_PRIV_ID = "priv_id"
    ROLE_GROUP_NOTE = "note"

    # userRoleGroupModel
    USER_ROLE_GROUP_TABLE = "user_role_group"
    USER_ROLE_GROUP_ID = "user_role_group_id"
    USER_ROLE_GROUP_USER_ID = "user_id"
    USER_ROLE_GROUP_TBL_ID = "tbl_id"
    USER_ROLE_GROUP_ROLE_GROUP_ID = "role_group_id"
    USE_ROLE_GROUP_NOTE = "note"

    # FormListIDs
    NODE_MANAGE_FORM_LIST_ID = 1
    FORM_MANAGE_FORM_LIST_ID = 2
    ABOUT_US_FORM_LIST_ID = 15
    CHAT_MESSAGE_FORM_LIST_ID = 21
    ANNOUNCEMENT_FORM_LIST_ID = 25
    ATTENDANCE_FORM_LIST_ID = 7
    DOCUMENT_STUDENT_FORM_LIST_ID = 33
    ATTRIBUTE_FORM_LIST_ID = 13
    CALENDAR_FORM_LIST_ID = 14
    EMAIL_TEMPLATE_FORM_LIST_ID = 30
    STUDENT_ENROLLMENT_FORM_LIST_ID = 6
    TEACHER_ENROLLMENT_FORM_LIST_ID = 31
    FEEDBACK_FORM_LIST_ID = 27
    LMS_FORM_LIST_ID = 23
    VIDEO_FORM_LIST_ID = 46
    MARK_SHEET_FORM_LIST_ID = 17
    PAPER_MAPPING_FORM_LIST_ID = 10
    PAPER_LIST_FORM_LIST_ID = 8
    ENROLLED_PAPERS_FORM_LIST_ID = 11
    SUBSCRIPTION_FORM_LIST_ID = 29
    PAYMENT_GATEWAY_FORM_LIST_ID = 16
    PAYMENT_A_FORM_LIST_ID = 28
    PROGRESS_CATCHUP_FORM_LIST_ID = 26
    ASSESSMENT_QUIZ_MAPPING_FORM_LIST_ID = 22
    REGISTRATION_ADMIN_FORM_LIST_ID = 3
    REGISTRATION_STUDENT_FORM_LIST_ID = 4
    REGISTRATION_PARENT_FORM_LIST_ID = 5
    REGISTRATION_TEACHER_FORM_LIST_ID = 24
    # UPDATE THIS VALUE
    REGISTRATION_NON_ACADEMIC_FORM_LIST_ID = 25
    NO_FORM_LIST_ID = 0
    TEACHER_PAYMENT_FORM_LIST_ID = 25
    CGC_REGISTRATION_STUDENT_FORM_LIST_ID = 32
    REGISTRATION_B_FORM_LIST_ID = 38
    REGISTRATION_C_FORM_LIST_ID = 43
    REGISTRATION_B_TEACHER_FORM_LIST_ID = 40 
    STUDENT_ENROLLMENT_B_FORM_LIST_ID = 42

    EVALUATE_A_FORM_LIST_ID = 35
    EVALUATE_B_FORM_LIST_ID = 37
    
    #main table if 
    REGISTRATION_B_STUDENT_TABLE_ID = 36
    REGISTRATION_C_STUDENT_TABLE_ID = 41
    REGISTRATION_B_TEACHER_TABLE_ID = 38
    # UPDATE THIS VALUE
    REGISTRATION_B_NON_ACADEMIC_STAFF_TABLE_ID = 39
    
    
    #edf_academic
    OFFERED_PROGRAM_TABLE_ID = 45

    # user_management schema
    USER_MANAGEMENT_SCHEMA = "user_management"

    # studentUserModel
    STUDENT_USER_TABLE = "student_user"
    STUDENT_USER_ID = "user_id"
    STUDENT_USER_EMAIL = "user_email"
    USER_AGREEMENT_STATUS = "user_agreement_status"
    STUDENT_USER_STU_ID = "student_id"
    TABLE_LOG_ID = "table_log_id"

    # studentUserRoleModel
    STUDENT_USER_ROLE_TABLE = "student_user_role"
    STUDENT_USER_ROLE_ID = "user_role_id"
    MODULE = "module"
    STUDENT_USER_ROLE_ASSIGNED_BY = "assigned_by"
    STUDENT_USER_ROLE_FROM_DATE = "from_date"
    STUDENT_USER_ROLE_TO_DATE = "to_date"
    STUDENT_USER_ROLE_MODEL = "studentUserRoleModel"

    # staffUserModel
    STAFF_USER_TABLE = "staff_user"
    STAFF_USER_ID = "user_id"
    STAFF_USER_EMAIL = "user_email"
    STAFF_USER_STAFF_ID = "staff_id"
    STAFF_USER_DESIGNATION = "user_designation"
    STAFF_AGREEMENT_STATUS = "agreement_status"

    # staffUserRoleModel
    STAFF_USER_ROLE_TABLE = "staff_user_role"
    STAFF_USER_ROLE_ID = "user_role_id"
    STAFF_USER_ROLE_ASSIGNED_BY = "assigned_by"
    STAFF_USER_ROLE_FROM_DATE = "from_date"
    STAFF_USER_ROLE_TO_DATE = "to_date"
    STAFF_USER_ROLE_MODEL = "staffUserRoleModel"

    #userTypeModel
    USER_TYPE_TABLE = "user_type"
    USER_TYPE_ID = "user_type_id"
    ROLE_USER_TYPE = "user_type"
    ENROLL_TYPE = "enrollType"

    # RoleModel
    ROLE_TABLE = "role"
    ROLE_NAME = "role_name"
    ROLE_DESC = "role_desc"
    ROLE_CODE_LIST = "role_code_list"
    ROLE_USER_TYPE_ID = "role_user_type_id"

    # AcceptTermModel
    ACCEPT_TERM_TABLE = "accept_term"
    ACCEPT_TERM_ID = "term_id"
    ACCEPT_TERM_CONTENT = "content"

    # question schema
    QUESTION_SCHEMA = "question"

    # questionModel
    QUESTION_TABLE = "question"
    QUESTION_TITLE = "title"
    QUESTION_CONTENT = "content"
    QUESTION_ANSWER = "answer"
    QUESTION_TAGS = "tags"
    QUESTION_GUIDANCE = "guidence"
    QUESTION_SUBQUESTIONS = "sub_questions"
    QUESTION_ISSUBQUESTION = "is_subquestion"
    QUESTION_ISCONTENTBLOB = "is_content_blob"
    QUESTION_ISANSWERBLOB = "is_answer_blob"
    QUESTION_IS_PASSAGE = "is_passage"
    QUESTION_PASSAGE_ID = "passage_id"
    QUESTION_PASSAGE_CONTENT = "passage_content"
    QUESTION_SECTION_ID = "section_id"
    QUESTION_SECTION_NAME = "section_name"
    QUESTION_SECTION_TITLE = "section_title"
    QUESTION_PART_ID = "part_id"
    QUESTION_PART_NAME = "part_name"
    ASSESSMENT_PART_ID  = "assessment_part_id"
    PART_TITLE = "part_title"
    ALLOW_INSTRUCTION = "allow_instruction"
    ALLOW_SECTION_INSTRUCTION = "allow_section_instruction"
    SECTION_INSTRUCTION = "section_instruction"
    ALLOW_PART_INSTRUCTION = "allow_part_instruction"
    PART_INSTRUCTION = "part_instruction"

    # questionShareModel
    QUESTION_SHARE_TABLE = "question_share"
    QUESTION_SHARED_WITH = "shared_with"
    QUESTION_SHARED_BY = "shared_by"

    # question schema meta data tables
    QUESTION_AUTHOR_TABLE = "author"
    QUESTION_CATEGORY_TABLE = "category"
    QUESTION_CHAPTER_TABLE = "chapter"
    QUESTION_DIFFICULTY_TABLE = "difficulty"
    QUESTION_GRADE_TABLE = "grade"
    QUESTION_LANGUAGE_TABLE = "language"
    QUESTION_PRIVILEGE_TABLE = "privilege"
    QUESTION_TYPE_TABLE = "type"
    QUESTION_ANSWER_TYPE_TABLE = "answer_type"
    QUESTION_PASSAGE_TABLE = "passage"
    QUESTION_PASSAGE_TYPE_TABLE = "passage_type"
    QUESTION_SOURCE_TABLE = "source"
    QUESTION_SUBJECT_TABLE = "subject"
    QUESTION_TERM_TABLE = "term"
    QUESTION_YEAR_TABLE = "year"

    # assessment_schema
    ASSESSMENT_SCHEMA = "assessment"

    # assessmentAssessorModel
    ASSESSMENT_ASSESSOR_TABLE = "assessment_assessor"
    USER_ROLE_ID = "user_role_id"
    USER_ROLE_ASSIGNED_BY = "assigned_by"
    USER_ROLE_FROM_DATE = "from_date"
    USER_ROLE_TO_DATE = "to_date"
    USER_ROLE_STATUS = "status"
    ADD_DATA = "addData"
    DELETE_DATA = "deleteData"

    # assessmentAutoShuffleModel
    ASSESSMENT_AUTOSHUFFLE_TABLE = "assessment_autoshuffle"
    AUTO_SHUFFLE = "auto_shuffle"

    # assessmentModel
    ASSESSMENT_TABLE = "assessment"
    ASSESSMENT_ADMIN = "assessment_admin"
    PROCTOR_REQUIREMENT = "proctor_requirement"
    ASSESSMENT_PROGRAM_ID = "assessment_program_id"
    ASSESSMENT_STATE = "assessment_state"
    TERMS_CONTENT = "terms_content"
    ADDITIONAL_INFO = "additional_info"
    ASSESSMENT_STATE_TYPES = ["Initial", "Ready", "Review", "Published", "Retired", "InReview", "ReferBack", "ReviewCompleted", "ProofReading", "DataEntryVerification", "ReadyToPublish"]
    ASSESSMENT_COMMENT_TYPES = ["MAIN", "SUB", "REVIEW"]
    TEMPLATE_ID = "template_id"
    NO_OF_PARTS = "no_of_parts"
    PART_NOTATION_ID = "part_notation_id"

    # assessmentProgramModel
    ASSESSMENT_PROGRAM_TABLE = "assessment_program"
    TITLE = "title"
    ASSESSMENT_PROG_ADMIN = "assessment_program_admin"
    ASMT_PROG_FROM_DATE = "from_date"
    ASMT_PROG_TO_DATE = "to_date"
    ASSESSMENT_PROG_STATE = "assessment_program_state"

    # assessmentQuestionModel
    ASSESSMENT_QUESTION_TABLE = "assessment_question"
    ASSESSMENT_QUESTION_ID = "assessment_question_id"
    MARK_ALLOCATION = "mark_allocation"
    QUESTION_NUMBER = "question_number"
    ASSESSOR_ID = "assessor_id"
    SECTION_ID = "section_id"
    IS_OPTIONAL = "is_optional"

    # assessmentScheduleModel
    ASSESSMENT_SCHEDULE_TABLE = "assessment_schedule"
    START_TIME = "start_time"
    EXAM_TIME_INTERVAL = "exam_time_interval"
    BUFFER_TIME = "buffer_time"
    SCHEDULED_BY = "scheduled_by"
    EXAM_TIME_INTERVAL_UNIT_ID = "exam_time_interval_unit_id"
    BUFFER_TIME_UNIT_ID = "buffer_time_unit_id"
    IS_SET_TIME_LIMIT = "is_set_time_limit"

    # assessmentTermsConditionsModel
    ASSESSMENT_TERMS_CONDITIONS_TABLE = "assessment_term_condition"
    ASSESSMENT_TERMS_CONDITIONS_ID = "term_condition_id"
    ASSESSMENT_TERMS_CONDITIONS_CONTENT = "content"
    ASSESSMENT_TERMS_CONDITIONS_LANGUAGE_ID = "language_id"

    # assessmentOperationModel
    ASSESSMENT_OPERATION_TABLE = "assessment_operation"
    ASSESSMENT_OPERATION_ID = "operation_id"
    ASSESSMENT_OPERATION_COMPLETED = "operation_completed"
    ASSESSMENT_OPERATION_ASSESSMENT_ID = "asmnt_id"
    ASSESSMENT_OPERATION_EMPLOYEE_ID = "employee_id"
    ASSESSMENT_OPERATION_ASSIGN_BY = "assign_by"

    # assessmentOperationCommentsModel
    ASSESSMENT_OPERATION_COMMENT_TABLE = "assessment_operation_comments"
    ASSESSMENT_OPERATION_COMMENT_ID = "asmnt_operation_comment_id"
    ASSESSMENT_OPERATION_COMMENT_OPERATION_ID = "asmnt_operation_id"
    ASSESSMENT_OPERATION_COMMENT = "comment"

    # assessmentOperationLogModel
    ASSESSMENT_OPERATION_LOG_TABLE = "assessment_operation_logs"
    ASSESSMENT_OPERATION_LOG_ID = "operation_log_id"
    ASSESSMENT_OPERATION_LOG_OPERATION_ID = "assessment_operation_id"
    ASSESSMENT_OPERATION_LOG_USER_ID = "user_id"
    ASSESSMENT_OPERATION_LOG_TITLE = "log_title"
    ASSESSMENT_OPERATION_LOG_TEXT = "log_text"

    # attemptModel
    ASSESSMENT_ATTEMPT_TABLE = "attempt"
    NO_OF_ATTEMPTS = "no_of_attempts"

    # unitModel
    ASSESSMENT_SCHEDULE_UNIT_TABLE = "unit"
    ASSESSMENT_SCHEDULE_UNIT_ID = 'unit_id'
    ASSESSMENT_SCHEDULE_UNIT = "unit"

    # statusModel
    ASSESSMENT_STATUS_TABLE = "status"
    ASSESSMENT_STATUS_ID = 'status_id'
    ASSESSMENT_STATUS = "status"
    ASSESSMENT_STATUS_DESCRIPTION = "description"
    ASSESSMENT_STATUS_DISPLAY_ORDER = "display_order" 

    # notationModel
    NOTATION_TABLE = "notation"
    NOTATION_ID = "notation_id"
    NOTATION_TYPE = "notation_type" 
    NOTATION_VALUE = "notation_value"
    NOTATION_DESCRIPTION = "description"
    NOTATION_CREATED_BY = "created_by"
    NOTATION_STATUS_ID = "status_id"  

    # assessment schema meta data tables
    ASSESSMENT_CATEGORY_TABLE = "category"

    # candidate_schema
    CANDIDATE_SCHEMA = "candidate"

    # candidateAnswerModel
    CANDIDATE_ANSWER_TABLE = "candidate_answer"
    TEACHER_GRADE_TABLE = "teacher_grade"
    ANSWER_ID = "answer_id"
    ANSWER_CONTENT = "answer_content"
    ANSWER_STATE = "answer_state"
    GRADED_BY = "graded_by"
    MARK_OBTAINED = "mark_obtained"
    QUESTIONS = "questions"
    DELETE_QUESTIONS = "delete_questions"

    # candidateGradeReportModel
    CANDIDATE_GRADE_REPORT_TABLE = "candidate_grade_report"
    TEACHER_GRADE_REPORT_TABLE = "teacher_grade_report"
    ATTEMPT_START_TIME = "attempt_start_time"
    ATTEMPT_END_TIME = "attempt_end_time"
    ATTEMPT_VALIDITY = "attempt_validity"
    PROCTOR_REMARKS = "proctor_remarks"
    ASSESSOR_REMARKS = "assessor_remarks"
    FINAL_GRADE = "final_grade"
    FINALIZED_BY = "finalized_by"
    CANDIDATES = "candidates"

    # candidateGradeScaleModel
    CANDIDATE_GRADE_SCALE_TABLE = "candidate_grade_scale"
    SCALE_ID = "scale_id"
    MIN_MARKS = "min_marks"
    MAX_MARKS = "max_marks"
    GRADE = 'grade'
    REMARKS = 'remarks'

    # candidateModel
    CANDIDATE_TABLE = "candidate"
    STUDENT_ID = "student_id"
    PARENT_USER_ID = "parent_user_id"
    CANDIDATE_STATUS = "candidate_status"
    CANDIDATE_STATUS_TYPES = ["Assigned", "Onprogress", "Finished"]
    CANDIDATE_LIST = "candidate_list"

    # sourceModel
    SOURCE_MODEL = "sourceModel"
    SOURCE_TABLE = "source"
    SOURCE_ID = "source_id"
    SOURCE = "source"

    # typeModel
    QTYPE = "qtype"
    QUESTION_TYPE = "question_type"
    QTYPE_ID = "type_id"

    # answertypeModel
    QUESTION_ANSWER_TYPE = "answer_type"
    QUESTION_ANSWER_TYPE_ID = "answer_type_id"

    # passageModel
    PASSAGE_ID = "passage_id"
    PASSAGE_TITLE = "title"
    PASSAGE_CONTENT = "content"
    PASSAGE_DESCRIPTION = "description"
    PASSAGE_STATUS_ID = "status_id"
    PASSAGE_CREATED_BY = "created_by"

    # passageTypeModel
    PASSAGE_TYPE_ID = "passage_type_id"
    PASSAGE_TYPE_NAME = "name"
    PASSAGE_TYPE_DESCRIPTION = "description"
    PASSAGE_TYPE_STATUS_ID = "status_id"
    PASSAGE_TYPE_CREATED_BY = "created_by"

    # AppConfigModel
    APP_CONFIG_TABLE = "AppConfig"
    APP_CONFIG_ID = "AppConfigID"
    APP_CONFIG_NAME = "Name"
    APP_CONFIG_VALUE = "Value"
    APP_CONFIG_STATUS = "Status"
    APP_CONFIG_DESCRIPTION = "Description"

    # flask mail configuration
    MAIL_SERVER = "MAIL_SERVER"
    MAIL_PORT = "MAIL_PORT"
    MAIL_USE_TLS = "MAIL_USE_TLS"
    MAIL_USE_SSL = "MAIL_USE_SSL"
    MAIL_SECRET_KEY = "MAIL_SECRET_KEY"
    MAIL_SALT = "MAIL_SALT"
    MAIL_USERNAME = "MAIL_USERNAME"
    MAIL_PASSWORD = "MAIL_PASSWORD"
    MAIL_PURPOSES = ['registration', 'enrollment', 'subscription', 'exam', 'support']

    # common usage
    NODE_MID = "node_mid"
    ANCHOR_NODE_MID = "anchor_node_mid"
    NODE_ID = "node_id"
    USER_ID = "user_id"
    EMPLOYE_TYPE ='employeeType'
    EMPLOYE_TYPES = ['TEACH','MASAD','DEOP']
    TEACHER_ID = "teacher_id"
    ROLE_CODE = "role_code"
    ASSESSMENT_ID = "assessment_id"
    ASSESSMENT_NAME = "assessment_name"
    ASSESS_NAME = "assess_name"
    ENROLLMENT_CREATE_USER_ID = "enrollment_create_user_id"
    ENROLLMENT_CREATE_USER_TABLE_ID = "enrollment_create_user_table_id"
    CANDIDATE_ID = "candidate_id"
    ATTEMPT_NO = "attempt_no"
    USER_TYPE = "userType"
    TOTAL_MARK_ALLOCATION = 'total_mark_allocation'
    TOTAL_MARK_OBTAINED = 'total_mark_obtained'
    GRADE = 'grade'
    IS_ANSWER_CONTENT_BLOB = "is_answer_content_blob"
    CREATED_BY = "created_by"
    CREATED_BY_TABLE_ID = "created_by_table_id"
    LAST_UPDATED_BY = "last_updated_by"
    LAST_UPDATED_BY_TABLE_ID = "last_updated_by_table_id"
    LAST_UPDATED_BY = "last_updated_by"
    ADDED_BY = "added_by"
    ACTION = "action"
    QUESTION_ID = "question_id"
    QUESTION_LIST = "question_list"
    PAPER_LIST = "paper_list"
    LANGUAGE_ID = "language_id"
    DIFFICULTY_ID = "difficulty_id"
    QUESTION_DIFFICULTY = "question_difficulty"
    CATEGORY_ID = "category_id"
    QUESTION_CATEGORY = "question_category"
    GRADE_ID = "grade_id"
    AUTHOR_ID = "author_id"
    CHAPTER_ID = "chapter_id"
    SUBJECT_ID = "subject_id"
    TERM_ID = "term_id"
    YEAR_ID = "year_id"
    PRIVILEGE_ID = "privilege_id"
    SOURCE_ID = "source_id"
    ATTEMPT_NO_ID = "attempt_no_id"
    ASSESSMENT = "assessment"
    TOTAL_COUNT = "total_count"
    ASSESSMENT_MODULE = "Assessment"
    SCHEDULE = "schedule"
    USER_ROLE = "user_role"
    USER_ROLES = "user_roles"
    NEW_ROLES = "new_roles"
    ASSESSORS = "assessors"
    CHIEF_ASSESSOR = "chief_assessor"
    CREATE_USER_ID = "create_user_id"
    CREATE_USER_TABLE_ID = "create_user_table_id"
    ASSIGNED_BY = "assigned_by"
    ROLE_CODE_ASSESSOR = "ASSR"
    ROLE_CODE_CHIEF_ASSESSOR = "CASS"
    ROLE_CODE_ASSESSMENT_ADMIN = "ASAD"
    ROLE_CODE_CANDIDATE = "CNDT"
    ROLE_CODE_TEACHER = "TEACH"
    ROLE_CODE_MAIN_ASSESSMENT_ADMIN = "MASAD"
    ROLE_CODE_DATA_ENTRY_OPERATOR = "DEOP"
    ASSESSMENT_QUESTIONS = "assessmentQuestions"
    NAME = "name"
    PHONE_NUMBER = "phone_number"
    ADDRESS_1 = "address_1"
    ADDRESS_2 = "address_2"
    HOUSENUMBER = "houseNumber"
    STREET = "street"
    POSTALCODE = "postalcode"
    COUNTRY = "country"
    USER_STATUS_ID = "user_status_id"
    UTF_8 = "UTF-8"
    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"
    ITEMS = "items"
    CHOICE_IDS = "choice_ids"
    CHOICES = "choices"
    USER_NAME = "user_name"
    USER_TABLE_ID = "user_table_id"
    ENCRYPTED_USER_ID = "encrypted_user_id"
    ENCRYPTED_USER_TABLE_ID = "encrypted_user_table_id"
    IS_LOGIN_USER = "is_lg_user"
    USER_CODE = "user_code"
    STU_ID = "stu_id"
    ROOT_NODE_ID = 100
    SUPER_ADMIN_ID = 1
    SUPER_ADMIN_TABLE_ID = 1
    ADMIN_TABLE_ID = 1
    PARENT_TABLE_ID = 3
    MULTI_PARENT_TABLE_ID = 28
    STUDENT_TABLE_ID = 2
    TEACHER_TABLE_ID = 10
    ACTIVE_STATUS_ID = 1
    ADMIN_MODULE = "Manage Admin"
    STUDENT_MODULE = "Manage Student"
    PARENT_MODULE = "Manage Parent"
    TEACHER_MODULE = "Manage Teacher"
    ADMIN_PRIMARY_ROLE_CODE = "SYST"
    STUDENT_PRIMARY_ROLE_CODE = "STUD"
    PARENT_PRIMARY_ROLE_CODE = "PARD"
    TEACHER_PRIMARY_ROLE_CODE = "ASSR"
    CGC_STUDENT_TABLE_ID = 30
    ROLE_CODE_SECURITY_ADMIN = "SECAD"
    
    # cgc education model

    ID = "id"
    FULL_NAME = "full_name"
    FIRST_NAME = "first_name"
    LAST_NAME = "last_name"
    NAME_OF_CERTIFICATE = "name_of_certificate"
    NAME_AS_NIC = "name_as_nic"
    USER_APPROVAL = "user_approval"
    INFO_APPROVAL = "info_approval"
    DOB = "dob"
    GENDER = "gender"
    MEDIUM = "medium"
    SHEDULE = "shedule"
    NATIONALITY = "nationality"
    MOBILE = "mobile"
    MODE_OF_EMPLOYMENT = "mode_of_employment"
    HIGHER_EDUCATIONAL_QUALIFICATIONS = "higher_educational_qualifications"
    HIGHER_PROFESSIONAL_QUALIFICATIONS = "higher_professional_qualifications"
    INDUSTRY_EXPERIENCE = "industry_experience"
    TEACHING_EXPERIENCE = "teaching_experience"
    
    PROFESSIONAL_COOKERY = "professional_cookery"
    PASTRY_AND_BAKERY = "pastry_and_bakery"
    PASTRY_AND_BAKERY_L4 = "pastry_and_bakery_l4"
    PASTRY_AND_BAKERY_L4_2 = "pastry_and_bakery_l4_2"
    PROFESSIONAL_AND_BAKERY_L4 = "professional_and_bakery_l4"
    PROFESSIONAL_AND_BAKERY_L4_2 = "professional_and_bakery_l4_2"


    
    HOME = "home"
    OFFICE = "office"
    ADDRESS_FOR_CORRESPONDENCE = "address_for_correspondence"
    PERMANENT_ADDRESS = "permanent_address"
    WORK_EXPERIENCE = "work_experience"
    OL_YEAR = "ol_year"
    OL_SCHOOL = "ol_school"
    AL_YEAR = "al_year"
    AL_SCHOOL = "al_school"
    OL = "ol"
    AL = "al"
    GRADE8 = "grade8"
    GRADE9 = "grade9"
    GRADE10 = "grade10"
    ENGLISH_ABILITY = "english_ability"
    MIN_ENTRY_QUALIFICATION = "min_entry_qualification"
    NAME_DESIGNATION = "name_designation"
    COMMENTS = "comments"
    OVERSEAS_NIC_PASSPORT = "overseas_nic_passport"
    OVERSEAS_EDUCATIONAL_DOC = "overseas_educational_doc"
    OVERSEAS_COLOR_PHOTO = "overseas_color_photo"
    OVERSEAS_WORK_EXPERIENCE_DOC = "overseas_work_experience_doc"

    CGC_EDUCATIONAL_QUALIFICATIONS = "cgc_educational_qualifications"
    CGC_UPLOADS = "cgc_uploads"
    UPLOADS ="uploads"
    TEACHER_UPLOADS = "teacher_uploads"
    NON_ACADEMIC_STAFF_UPLOADS = "non_academic_staff_uploads"
    GRADE = "grade"
    INSTITUTION = "institution"
    OTHER_DETAILS = "other_details"
    OTHER_QUALIFICATION = "other_qualification"
    QUALIFICATION = "qualification"
    ACADEMIC_YEAR = "academic_year"
    SHORT_CODE = "short_code"
    
    ASSESSMENT_REVIEW_LOG_TITLE = "log_title"
    ASSESSMENT_REVIEW_LOG_TEXT = "log_text"
    
    
    #registartion_b
    EDUCATIONALQUALIFICATIONS = "educational_qualifications"
    
    #registration b email
    REGISTRATION_EMAIL = "registration_email"
    REG_EMAIL_ID = "id"
    REG_USER_ID = "user_id"
    REG_USER_TABLE_ID = "user_table_id"
    TEMPLATE_NAME = "template_name"
    REG_NOTE = "reg_note"
    
    
    #upload model 
    
    UPLOAD_ID = "id"
    UPLOAD_USER_ID = "user_id"
    UPLOAD_USER_TABLE_ID = "user_table_id"
    UPLOAD_CREATE_USER_TABLE_ID = "create_user_table_id"
    UPLOAD_CREATE_USER_ID = "create_user_id"
    UPLOAD_UPLOAD_TYPE_ID = "upload_type_id"
    UPLOAD_CONTAINER_ID = "container_id"
    UPLOAD_BLOB_ID = "blob_id"

    # cgc upload model

    CGC_UPLOAD_ID = "id"
    CGC_UPLOAD_USER_ID = "user_id"
    CGC_UPLOAD_USER_TABLE_ID = "user_table_id"
    CGC_UPLOAD_CREATE_USER_TABLE_ID = "create_user_table_id"
    CGC_UPLOAD_CREATE_USER_ID = "create_user_id"
    CGC_UPLOAD_UPLOAD_TYPE_ID = "upload_type_id"
    CGC_UPLOAD_CONTAINER_ID = "container_id"
    CGC_UPLOAD_BLOB_ID = "blob_id"
    

    # cgcUploadTypeModel
    CGC_UPLOAD_TYPE_MODEL = "cgcUploadTypeModel"
    CGC_UPLOAD_TYPE_TABLE = "cgc_upload_type"
    CGC_UPLOAD_TYPE_ID = "type_id"
    CGC_UPLOAD_TYPE_NAME = "name"
    CGC_UPLOAD_TYPE_DESCRIPTION = "description"

    # tenantModel
    TENANT_TABLE = "tenants"
    TENANT_ID = "tenant_id"
    TENANT_NAME = "tenant_name"
    TENANT_DESCRIPTION = "description"
    TENANT_STATUS_ID = "status_id"
    TENANT_CREATED_BY = "created_by"

    # globalParameterModel
    GLOBAL_PARAMETER_TABLE = "global_parameters"
    GLOBAL_PARAMETER_ID = "parameter_id"
    GLOBAL_PARAMETER_NAME = "parameter_name"
    GLOBAL_PARAMETER_DESCRIPTION = "description"
    GLOBAL_PARAMETER_DEFAULT_VALUE = "default_value"
    GLOBAL_PARAMETER_STATUS_ID = "status_id"
    GLOBAL_PARAMETER_CREATED_BY = "created_by"

    # tenantParameterModel
    TENANT_PARAMETER_TABLE = "tenant_parameters"
    TENANT_PARAMETER_ID = "tenant_parameter_id"
    TENANT_PARAMETER_TENANT_ID = "tenant_id"
    TENANT_PARAMETER_TENANT_NAME = "tenant_name"
    TENANT_PARAMETER_PARAMETER_ID = "parameter_id"
    TENANT_PARAMETER_PARAMETER_NAME = "parameter_name"
    TENANT_PARAMETER_DEFAULT_VALUE = "default_value"
    TENANT_PARAMETER_OVERRIDE_VALUE = "override_value"
    TENANT_PARAMETER_STATUS_ID = "status_id"
    TENANT_PARAMETER_CREATED_BY = "created_by"

    # tenantLogoModel
    TENANT_LOGO_TABLE = "tenant_logos"
    TENANT_LOGO_ID = "logo_id"
    TENANT_LOGO_DATA = "logo_data"
    TENANT_LOGO_TITLE = "title"
    TENANT_LOGO_DESCRIPTION = "description"
    TENANT_LOGO_MIME_TYPE = "mime_type"
    TENANT_LOGO_BYTE_SIZE = "byte_size"
    TENANT_LOGO_STATUS_ID = "status_id"
    TENANT_LOGO_CREATED_BY = "created_by"
    
    
    # Action Model
    USER_ROLE_PERMISSION = "user_role_permission"
    ACTION_MODEL = "action"
    
    # Function model
    FUNCTION_MODEL = "function"
    
    # Role Permission Model
    ROLE_PERMISSION = "role_permission"
    
    # User permission model
    USER_PERMISSION = "user_permission"

    ROLE_FUNCTIONS = [
                        "Authresp",
                        "AcceptTerms",
                        "Login",
                        "Test",
                        "AssessmentsLibrary",
                        "Finalize",
                        "SetupAssessment",
                        "StudentView",
                        "Grade",
                        "GradeReport",
                        "TeacherGradeReport",
                        "AssessmentSettings",
                        "Configurations",
                        "QuestionStatistics",
                        "AssessmentReview",
                        "QuestionsLibrary",
                        "NewQuestion",
                        "CreateQuestion",
                        "CreateQuestionAddToAssessment",
                        "EditQuestion",
                        "FinalizeNewQuestion",
                        "ESadmin",
                        "Educator",
                        "SignIn",
                        "Profile",
                        "Aehs",
                        "Aehsreg",
                        "ManageTeacher",
                        "ManageRegBTeacher",
                        "ManageStudent",
                        "ManageCgcStudent",
                        "ManageRegBStudent",
                        "ManageRegCStudent",
                        "ManageAdmin",
                        "ManageParent",
                        "MyCourses",
                        "AvailableCourses",
                        "AvailableCourseDetails",
                        "MyCourseDetails",
                        "ManageInvitations",
                        "ManageDashboard",
                        "ManageEnrollment",
                        "ManageEnrollmentB",
                        "ManageTeacherEnrollment",
                        "ManageAttendance",
                        "ManageAbout",
                        "ManageAboutB",
                        "ManageOrganizationAttribute",
                        "ManageSearch",
                        "CalendarApp",
                        "MainCalendar",
                        "FeedbackForm",
                        "ManageHierarchy",
                        "StudentProfile",
                        "RegBStudentProfile",
                        "PaperList",
                        "PaperMapping",
                        "FormAttachment",
                        "ManageForm",
                        "ManageNode",
                        "UserList",
                        "EvaluateB",
                        "EvaluateA",
                        "ManageDocuments",
                        "ManageAdminDocuments",
                        "ManageVideos",
                        "ManageMarksheet",
                        "ManageAnnonucement",
                        "Announcements",
                        "PaymentGateway",
                        "ManagePayment",
                        "ManageZoom",
                        "ManageSubscriptionMain",
                        "QuizMapping",
                        "ManageSettings",
                        "ManageSitemap",
                        "ManageStaff",
                        "ManageChat",
                        "ManageProgress",
                        "ManageCrm",
                        "SelfRegistration",
                        "RegisterStudent",
                        "MyRequests",
                        "SearchPapers",
                        "ParentStudentSignup",
                        "Register",
                        "TermsAndConditions",
                        "Conditions",
                        "Exams",
                        "EnrolledPaperList",
                        "ExamDetails",
                        "SelfGrade",
                        "ExamGradeReport",
                        "ExamAutoGradeReport",
                        "ViewExamQuestions",
                        "ExamReview",
                        "Subscriptions",
                        "AssessSubscriptions",
                        "AssessmentTemplate",
                        "QuestionPassage",
                        "ManageTeacherPayments",
                        "ManageMeetings",
                        "ProgramDetails"]

    ROLE_FORM_FUNCTIONS = [
                            "Assess",
                            "Assessment",
                            "Assessment-Enrolled",
                            "Attendance",
                            "CRM",
                            "Document",
                            "Enrollment",
                            "Exam",
                            "Feedback",
                            "Form",
                            "Info",
                            "LMS",
                            "Marks",
                            "Message",
                            "Module",
                            "Node",
                            "Notice",
                            "Payment",
                            "Progress",
                            "Registration",
                            "Registration-Group",
                            "Schedule",
                            "Video-Streaming",
                            "Zoom-Meeting",
                            "meeting",
                            "ProgramDetails"
        ]

    ROLE_COMBINED_FUNCTIONS = [
    "Authresp", "AcceptTerms", "Login", "SignIn", "Test",
    "AssessmentsLibrary", "Finalize", "SetupAssessment", "StudentView",
    "Grade", "GradeReport", "TeacherGradeReport", "AssessmentSettings",
    "Configurations", "QuestionStatistics", "AssessmentReview",
    "QuestionsLibrary", "NewQuestion", "CreateQuestion", "EditQuestion",
    "FinalizeNewQuestion", "ESadmin", "Educator", "Profile", "Aehs",
    "Aehsreg", "ManageTeacher", "ManageRegBTeacher", "ManageStudent",
    "ManageCgcStudent", "ManageRegBStudent", "ManageRegCStudent",
    "ManageAdmin", "ManageParent", "MyCourses", "AvailableCourses",
    "AvailableCourseDetails", "MyCourseDetails", "ManageInvitations",
    "ManageDashboard", "ManageEnrollment", "ManageTeacherEnrollment",
    "ManageAttendance", "ManageAbout", "ManageOrganizationAttribute",
    "ManageSearch", "CalendarApp", "MainCalendar", "FeedbackForm",
    "ManageHierarchy", "StudentProfile", "PaperList", "PaperMapping",
    "FormAttachment", "ManageForm", "ManageNode", "UserList",
    "EvaluateA", "EvaluateB", "ManageDocuments", "ManageAdminDocuments",
    "ManageVideos", "ManageMarksheet", "ManageAnnouncement", "Announcements",
    "PaymentGateway", "ManagePayment", "ManageZoom", "ManageSubscriptionMain",
    "QuizMapping", "ManageSettings", "ManageSitemap", "ManageStaff",
    "ManageChat", "ManageProgress", "ManageCrm", "SelfRegistration",
    "RegisterStudent", "MyRequests", "SearchPapers", "ParentStudentSignup",
    "Register", "TermsAndConditions", "Exams", "ExamDetails", "SelfGrade",
    "ExamGradeReport", "ExamAutoGradeReport", "ViewExamQuestions",
    "ExamReview", "Subscriptions", "AssessSubscriptions", "AssessmentTemplate",
    "QuestionPassage", "ManageTeacherPayments", "ManageMeetings",
    "Assessment", "Attendance", "CRM", "Document", "Enrollment",
    "Exam", "Feedback", "Form", "Info", "LMS", "Marks", "Message",
    "Module", "Node", "Notice", "Payment", "Progress", "Registration",
    "RegistrationGroup", "Schedule", "VideoStreaming", "ZoomMeeting",
    "Meeting","ProgramDetails"]


# Default Permission 
    
    ADMIN_DEFAULTS = [
        "ManageDashboard", 
        "ManageTeacher", 
        "ManageParent", 
        "ManageStudent", 
        "ManageReports",
        "MyProfile",
        "ManageAttendance",
        "StudentProfile",
        "Configurations",
        "ManageSettings",
        "ManageAccessControl",
    ]
    
    STUDENT_DEFAULTS = [
        "MyCourses", 
        "AvailableCourses", 
        "AvailableCourseDetails",
        "MyCourseDetails",
        "ManageDashboard",
        "ProgramDetails",
        "MyProfile",
        "StudentProfile"
    ]

    TEACHER_DEFAULTS = [
        "ViewAssessment", 
        "ManageAttendance",
        "ManageDashboard", 
        "ManageReports",
        "MyProfile",
        "StudentProfile"
    ]

    PARENT_DEFAULTS = [
        "RegisterStudent",
        "MyRequests", 
        "Subscriptions",
        "AssessSubscriptions",
        "ParentStudentSignup",
        "ManagePayment",
        "MainCalendar",
        "Announcements",
        "ProgramDetails"
    ]

    COMMON_DEFAULTS = [
        "MainCalendar",
        "Profile",
        "FeedbackForm",
        "TermsAndConditions",
        "ProgramDetails",
        "ManageDashboard"
    ]

    SEC_ADMIN_DEFAULTS = [
        "Configurations",
        "ManageSettings",
        "ManageAccessControl",
        "ManageDashboard", 
        "ManageTeacher", 
        "ManageParent", 
        "ManageStudent", 
        "ManageReports",
        "MyProfile",
    ]

    ROLE_ACTIONS = ["CREATE","UPDATE","DELETE","VIEW"]

    USER_TYPES = ["Admin", "SecAdmin", "Student","Parent","Teacher", "Employee"]

    USER_TYPE_DEFAULTS = {
        USER_TYPES[0]: ADMIN_DEFAULTS,
        USER_TYPES[1]: SEC_ADMIN_DEFAULTS,
        USER_TYPES[2]: STUDENT_DEFAULTS,
        USER_TYPES[3]: PARENT_DEFAULTS,
        USER_TYPES[4]: TEACHER_DEFAULTS,
        USER_TYPES[5]: COMMON_DEFAULTS,
    }
    
    # USER_TYPE_DEFAULTS = {
    #     USER_TYPES[0]: list(set(ADMIN_DEFAULTS).union(COMMON_DEFAULTS)),
    #     USER_TYPES[1]: list(set(SEC_ADMIN_DEFAULTS).union(COMMON_DEFAULTS)),
    #     USER_TYPES[2]: list(set(STUDENT_DEFAULTS).union(COMMON_DEFAULTS)),
    #     USER_TYPES[3]: list(set(PARENT_DEFAULTS).union(COMMON_DEFAULTS)),
    #     USER_TYPES[4]: list(set(TEACHER_DEFAULTS).union(COMMON_DEFAULTS)),
    #     USER_TYPES[5]: list(set(COMMON_DEFAULTS)),
        
    # }

    # Add these to your namespace.py file

    # Table names for audit logging
    AUDIT_LOG = "audit_log"
    RECENT_ACTIVITY = "recent_activity"
    SECURITY_EVENT = "security_event"

    # Blueprint name
    AUDIT_BLUEPRINT = "audit_api"

    # Operation types for audit logging
    OPERATION_TYPES = {
        'CREATE': 'CREATE',
        'READ': 'READ',
        'UPDATE': 'UPDATE',
        'DELETE': 'DELETE',
        'LOGIN': 'LOGIN',
        'LOGOUT': 'LOGOUT',
        'PERMISSION_CHECK': 'PERMISSION_CHECK',
        'PERMISSION_GRANT': 'PERMISSION_GRANT',
        'PERMISSION_REVOKE': 'PERMISSION_REVOKE',
        'ROLE_ASSIGN': 'ROLE_ASSIGN',
        'ROLE_REMOVE': 'ROLE_REMOVE',
        'PASSWORD_CHANGE': 'PASSWORD_CHANGE',
        'PASSWORD_RESET': 'PASSWORD_RESET',
        'ACCOUNT_LOCK': 'ACCOUNT_LOCK',
        'ACCOUNT_UNLOCK': 'ACCOUNT_UNLOCK',
        'DATA_EXPORT': 'DATA_EXPORT',
        'DATA_IMPORT': 'DATA_IMPORT',
    }

    # Severity levels
    SEVERITY_LEVELS = {
        'CRITICAL': 'critical',
        'HIGH': 'high',
        'MEDIUM': 'medium',
        'LOW': 'low',
        'INFO': 'info'
    }

    # Activity types for recent activity tracking
    ACTIVITY_TYPES = {
        'LOGIN': 'login',
        'LOGOUT': 'logout',
        'VIEW': 'view',
        'CREATE': 'create',
        'UPDATE': 'update',
        'DELETE': 'delete',
        'DOWNLOAD': 'download',
        'UPLOAD': 'upload',
        'SHARE': 'share',
        'PERMISSION_CHANGE': 'permission_change'
    }

    # Security event types
    SECURITY_EVENT_TYPES = {
        'UNAUTHORIZED_ACCESS': 'unauthorized_access',
        'PERMISSION_VIOLATION': 'permission_violation',
        'SUSPICIOUS_ACTIVITY': 'suspicious_activity',
        'BRUTE_FORCE_ATTEMPT': 'brute_force_attempt',
        'DATA_BREACH_ATTEMPT': 'data_breach_attempt',
        'ACCOUNT_COMPROMISE': 'account_compromise',
        'PRIVILEGE_ESCALATION': 'privilege_escalation',
        'MULTIPLE_FAILED_LOGINS': 'multiple_failed_logins',
        'UNUSUAL_ACCESS_PATTERN': 'unusual_access_pattern'
    }

    
# Default Permission 

    #academic schema
    INSTITUTION_TABLE = "institution"
    FACULTY_TABLE = "faculty"
    DEPARTMENT_TABLE = "department"
    PROGRAM_TYPE_TABLE = "program_type"
    LEVEL_TYPE_TABLE = "level_type"
    LEVEL_TABLE = "level"
    PROGRAM_TABLE = "program"
    COURSE_TABLE = "course"
    BATCH_TABLE = "batch"
    SEMESTER_TABLE = "semester"
    MODULE_TABLE = "module"
    LESSON_TABLE = "lesson"
    REQUIREMENT_TYPE_TABLE = "requirement_type"
    REQUIREMENT_TABLE = "requirement"
    PROGRAM_COURSE_TABLE = "program_course"
    COURSE_MODULE_TABLE = "course_module"
    OFFERED_COURSE_TABLE = "offered_course"
    OFFERED_PROGRAM_TABLE = "offered_program"
    PROGRAM_REGISTRATION_TABLE = "registration"
    COURSE_ENROLLMENT_TABLE = "enrollment"

    PRICE_CONFIG_TABLE = "price_config"
    INSTALLMENT_TYPE_TABLE = "installment_type"
    FEE_TYPE_TABLE = "fee_type"
    PAYMENT_PLAN_TABLE = "payment_plan"
    PRICE_TABLE = "price"
    PAYMENT_PLAN_PRICE_TABLE = "payment_plan_price"
    PAYMENT_PRICE_PLAN_TABLE = "payment_price_plan"
    
    LESSON_TABLE_ID = 48

    # Student Finance Schema Tables
    STUDENT_INVOICE_TABLE = "invoice"
    PAYMENT_SCHEDULE_TABLE = "payment_schedule"
    PAYMENT_TABLE = "student_payment"
    PLAN_ASSIGNMENT_TABLE = "payment_plan_assignment"

    NAME = "name"
    DESCRIPTION = "description"
    STATUS_ID = "status_id"
    INSTITUTION_ID = "institution_id"
    FACULTY_ID = "faculty_id"
    DEPARTMENT_ID = "department_id"
    PROGRAM_TYPE_ID = "program_type_id"
    LEVEL_TYPE_ID = "level_type_id"
    LEVEL_ID = "level_id"
    BATCH_ID = "batch_id"
    SEMESTER_ID = "semester_id"
    PROGRAM_ID = "program_id"
    COURSE_ID = "course_id"
    MODULE_ID = "module_id"
    PROGRAM_COURSE_ID = "program_course_id"
    COURSE_MODULE_ID = "course_module_id"
    OFFERED_COURSE_ID = "offered_course_id"
    OFFERED_PROGRAM_ID = "offered_program_id"
    REG_START_DATE = "reg_start_date"
    REG_STATUS_ID = "reg_status_id"
    REGISTERED_ON = "registered_on"
    REGISTERED_BY = "registered_by"
    REGISTERED_BY_TABLE_ID = "registered_by_table_id"
    PROGRAM_REGISTRATION_ID = "registration_id"
    COURSE_ENROLLMENT_ID = "enrollment_id"
    ENROLL_STATUS_ID ="enroll_status_id"
    ENROLLED_ON = "enrolled_on"
    ENROLLED_BY = "enrolled_by"
    ENROLLED_BY_TABLE_ID = "enrolled_by_table_id"
    ACTION = "action"
    ACTION_REASON = "action_reason"
    ACTION_PERFORMED_BY = "action_performed_by"
    ACTION_PERFORMED_BY_TABLE_ID = "action_performed_by_table_id"
    LESSON_ID = "lesson_id"
    REQUIREMENT_TYPE_ID = "requirement_type_id" 
    REQUIREMENT_ID = "requirement_id"
    ACADEMIC_STATUS_TYPES = [ "registration", "enrollment"]
    PROGRAM_REGISTRATION_STATUSES = [ "Pending", "Approved", "Rejected", "Withdrawn", "WaitingList"]
    PAYMENT_STATUS_TYPES = [ "payment_process_types", "invoice"] 
    PAYMENT_STATUSES = [ "Pending", "Approved", "OnHold", "Rejected", "Completed"]
    COURSE_ENROLLMENT_STATUSES = [ "Pending", "Approved", "Rejected", "Withdrawn", "WaitingList"]
    REGISTRATION_ENROLLMENT_ACTIONS = ["approve", "reject", "withdraw", "waitinglist"]

    PRICE_CONFIG_ID = "price_config_id"
    INSTALLMENT_TYPE_ID = "installment_type_id"
    FEE_TYPE_ID = "fee_type_id"
    PLAN_ASSIGNMENT_ID = "payment_plan_assignment_id"
    PAYMENT_SCHEDULE_ID = "payment_schedule_id"
    PAYMENT_PLAN_ID = "payment_plan_id"
    PRICE_ID = "price_id"
    PAYMENT_PLAN_PRICE_ID = "payment_plan_price_id"
    PAYMENT_PRICE_PLAN_ID = "payment_price_plan_id"
    PRICE = "price"
    REF_REC_ID = "ref_rec_id"
    REF_REC_TABLE_ID = "ref_rec_table_id"
    REF_REC_NAME = "ref_rec_name"
    REF_DATA = "ref_data"
    OPEN_FOR_ENROLLMENT_STATUS_ID = 31
    OPEN_FOR_REGISTRATION_STATUS_ID = 28
    PENDING_COURSE_ENROLLMENT_STATUS_ID = 38
    APPROVED_COURSE_ENROLLMENT_STATUS_ID = 39
    REJECTED_COURSE_ENROLLMENT_STATUS_ID = 40
    WITHDRAWN_COURSE_ENROLLMENT_STATUS_ID = 41
    WAITINGLIST_COURSE_ENROLLMENT_STATUS_ID = 43

class EndPoint:
    # about_us schema blueprint
    ABOUTUS_BLUEPRINT = "about_us"
    
    # about_us_b schema blueprint
    ABOUTUS_B_BLUEPRINT = "about_us_b"

    # about_us schema endpoint prefix
    ABOUTUS_PREFIX = "/api/manage/about-us-details"
    
    # about_us_b schema endpoint prefix
    ABOUTUS_B_PREFIX = "/api/manage/about-us-b-details"

    # chat schema blueprint
    CHAT_BLUEPRINT = "chat"

    # chat schema endpoint prefix
    CHAT_PREFIX = "/api/manage/chats"

    # announcement schema related blueprints
    ANNOUNCEMENT_BLUEPRINT = "announcement"
    NOTIFICATION_BLUEPRINT = "notification"

    # announcement schema related endpoint prefixs
    ANNOUNCEMENT_PREFIX = "/api/manage/announcements"
    NOTIFICATION_PREFIX = "/api/manage/notifications"

    # attendance schema blueprint
    ATTENDANCE_BLUEPRINT = "attendance"

    # attendance schema endpoint prefix
    ATTENDANCE_PREFIX = "/api/manage/attendances"

    # attribute schema blueprint
    ORGANIZATION_BLUEPRINT = "organization"

    # attribute schema endpoint prefix
    ORGANIZATION_PREFIX = "/api/manage/organizations"

    # calendar schema blueprint
    CALENDAR_BLUEPRINT = "calendar"
    
    # zoom schema blueprint
    ZOOM_BLUEPRINT = "zoom"

    # calendar schema endpoint prefix
    CALENDAR_PREFIX = "/api/manage/calendar-events"

    # email_settings schema blueprint
    EMAIL_TEMPLATE_BLUEPRINT = "email_template"

    # email_settings schema endpoint prefix
    EMAIL_TEMPLATE_PREFIX = "/api/manage/email-templates"

    # enrollment schema blueprint
    STUDENT_ENROLLMENT_BLUEPRINT = "student_enrollments"
    TEACHER_ENROLLMENT_BLUEPRINT = "teacher_enrollments"
    
    # enrollment_b schema blueprint
    STUDENT_ENROLLMENT_B_BLUEPRINT = "student_enrollments_b"
    
    # crm schema blueprint
    CRM_BLUEPRINT = "crm"
    CRM_FIELD_LIST_BLUEPRINT = "crm_field_list"
    CRM_LIST_ITEM_BLUEPRINT = "crm_list_item"

    # enrollment schema endpoint prefix
    STUDENT_ENROLLMENT_PREFIX = "/api/manage/student-enrollments"
    TEACHER_ENROLLMENT_PREFIX = "/api/manage/teacher-enrollments"
    
    # enrollment_b schema endpoint prefix
    STUDENT_ENROLLMENT_B_PREFIX = "/api/manage/student-enrollments_b"

    # feedback schema blueprint
    FEEDBACK_BLUEPRINT = "feedback"
    
    TEACHER_PAYMENT_BLUEPRINT = "teacher_payment"

    # feedback schema endpoint prefix
    FEEDBACK_PREFIX = "/api/manage/feedbacks"

    # public schema blueprints
    TABLE_LOG_BLUEPRINT = "table_log"
    TABLE_DISPLAY_FIELDS_BLUEPRINT = "table_display_fields"
    TABLE_MAP_BLUEPRINT = "table_map"

    # public schema endpoint prefixes
    TABLE_LOG_PREFIX = "/api/manage/table-logs"
    TABLE_DISPLAY_FIELDS_PREFIX = "/api/manage/table-display-fields"
    TABLE_MAP_PREFIX = "/api/manage/table-maps"

    # h_tree schema blueprints
    FORM_TYPE_BLUEPRINT = "form_type"
    FORM_LIST_BLUEPRINT = "form_list"
    NODE_FORM_MAP_BLUEPRINT = "node_form_map"
    TREE_MAIN_BLUEPRINT = "treeMain"

    # h_tree schema endpoint prefixes
    FORM_TYPE_PREFIX = "/api/manage/form-types"
    FORM_LIST_PREFIX = "/api/manage/form-lists"
    NODE_FORM_MAP_PREFIX = "/api/manage/node-form-maps"
    TREE_MAIN_PREFIX = "/api/manage/tree-main-hierarchy-nodes"

    # lms schema blueprint
    AZURE_BLUEPRINT = "azure"
    DOCUMENT_BLUEPRINT = "document"
    LEARN_DOCUMENT_BLUEPRINT = "learn_document"
    LEARN_DOCUMENT_TOPIC_BLUEPRINT = "learn_document_topic"
    LEARN_DOCUMENT_TYPE_BLUEPRINT = "learn_document_type"
    LEARN_CONTENT_BLUEPRINT = "learn_content"
    DOCUMENT_STUDENT_BLUEPRINT = "document_student"
    DEADLINE_BLUEPRINT = "deadline"
    
    # video schema blueprint
    VIDEO_BLUEPRINT = "video"
    
    # video proggress schema blueprint
    VIDEO_PROGRESS_BLUEPRINT = "video_progress"


    # lms schema endpoint prefixes
    AZURE_PREFIX = "/api/manage/azure-tokens"
    DOCUMENT_PREFIX = "/api/manage/documents"
    DOCUMENT_STUDENT_PREFIX = "/api/manage/student-documents"
    DEADLINE_PREFIX = "/api/manage/deadline"
    
    # video schema endpoint prefix
    VIDEO_PREFIX = "/api/manage/videos"
    VIDEO_PROGRESS_PREFIX = "/api/manage/video-progress"

    # mark_sheet schema blueprints
    MARKS_BLUEPRINT = "marks"
    MARK_SHEET_SUBJECT_BLUEPRINT = "mark_sheet_subject"
    SUBJECT_BLUEPRINT = "subject"
    
    #evaluate A schema blueprint 
    ITEM_BLUEPRINT = "item"
    FORM_BLUEPRINT = "form"
    CHOICE_BLUEPRINT = "choice"
    FORM_VIEW_BLUEPRINT = "form_view"
    
    #evaluate B schema blueprint 
    ITEM_BLUEPRINT_B = "item_b"
    FORM_BLUEPRINT_B = "form_b"
    CHOICE_BLUEPRINT_B = "choice_b"
    FORM_VIEW_BLUEPRINT_B = "form_view_b"

    # mark_sheet schema endpoint prefixes
    MARKS_PREFIX = "/api/manage/marks"
    MODULE_SUBJECT_PREFIX = "/api/manage/mark-sheet/subjects"
    REPORT_TITLE_PREFIX = "/api/manage/report-title"
    TEACHER_COMMENT_PREFIX = "/api/manage/teacher-overall-comment"
    
    
    # evaluate_a schema endpoint prefixes
    ITEMS_PREFIX = "/api/manage/item"
    FORM_PREFIX = "/api/manage/form"
    CHOICE_PREFIX = "/api/manage/choice"
    FORM_VIEW_PREFIX = "/api/manage/form-view"
    
    # evaluate_b schema endpoint prefixes
    ITEMS_PREFIX_B = "/api/manage/eveluate_b/item"
    FORM_PREFIX_B = "/api/manage/eveluate_b/form"
    CHOICE_PREFIX_B = "/api/manage/eveluate_b/choice"
    FORM_VIEW_PREFIX_B = "/api/manage/eveluate_b/form-view"

    # paper schema blueprints
    PAPER_BLUEPRINT = "paper"
    ENROLLED_PAPER_BLUEPRINT = "enrolled_paper"

    # paper schema endpoint prefixes
    PAPER_PREFIX = "/api/manage/papers"
    ENROLLED_PAPER_PREFIX = "/api/manage/enrolled-papers"

    # payment schema blueprints
    PAYMENT_BLUEPRINT = "payment"
    AMOUNT_BLUEPRINT = "amount"
    DISCOUNT_BLUEPRINT = "discount"
    PAYMENT_DOC_BLUEPRINT = "payment_doc"

    # payment schema endpoint prefixes
    PAYMENT_PREFIX = "/api/manage/payments"
    AMOUNT_PREFIX = "/api/manage/amounts"
    DISCOUNT_PREFIX = "/api/manage/discounts"
    PAYMENT_DOC_PREFIX = "/api/manage/payment_doc"

    # progress_catchup schema blueprint
    PROGRESS_CATCHUP_BLUEPRINT = "progress_catchup"

    # progress_catchup schema endpoint prefixe
    PROGRESS_CATCHUP_PREFIX = "/api/manage/progress-catchups"

    # quiz schema blueprint
    QUIZ_BLUEPRINT = "quiz"

    # quiz schema endpoint prefix
    QUIZ_PREFIX = "/api/manage/quizzes"

    # registration schema blueprints
    ADMIN_BLUEPRINT = "admin"
    TEACHER_BLUEPRINT = "teacher"
    INVITATION_BLUEPRINT = "invitation"
    USER_STAGING_BLUEPRINT = "user_staging"
    PRE_REGISTRATION_BLUEPRINT = "pre_registration"
    PARENT_BLUEPRINT = "parent"
    STUDENT_BLUEPRINT = "student"
    REGISTRATION_B_BLUEPRINT = "registration_b_blueprint"
    REGISTRATION_C_BLUEPRINT = "registration_c_blueprint"
    REGISTRATION_B_TEACHER_BLUEPRINT = "registration_b_teacher_blueprint"
    REGISTRATION_B_NONACADEMIC_BLUEPRINT = "registration_b_nonacademic_blueprint"
    STUDENT_ADDRESS_BLUEPRINT = "student_address"
    REGISTRATION_LIMIT_BLUEPRINT = "registration_limit"
    CGC_UPLOADS_BLUEPRINT = "cgc_uploads"
    STUDENT_QUALIFICATIONS_BLUEPRINT = "student_qualifications"
    STUDENT_WORK_EXPERIENCE_BLUEPRINT = "student_work_experience"
    STUDENT_UPLOADS_BLUEPRINT = "student_uploads"
    
    
    # registartion_b schema blueprints
    UPLOADS_BLUEPRINT = "uploads"
    TEACHER_UPLOADS_BLUEPRINT = "teacher_uploads"
    NON_ACADEMIC_UPLOADS_BLUEPRINT = "non_academic_uploads"
    
    UPLOADS_C_BLUEPRINT = "uploads_c"
    
    CRM_UPLOADS_BLUEPRINT = "uploads_crm"

    # registration schema endpoint prefixes
    ADMIN_PREFIX = "/api/manage/registration/admins"
    TEACHER_PREFIX = "/api/manage/registration/teachers"
    INVITATION_PREFIX = "/api/manage/registration/invitations"
    USER_STAGING_PREFIX = "/api/manage/registration/user_staging"
    PRE_REGISTRATION_PREFIX = "/api/manage/registrations"
    PARENT_PREFIX = "/api/manage/registration/parents"
    STUDENT_PREFIX = "/api/manage/registration/students"
    STUDENT_QUALIFICATION_PREFIX = "/api/manage/registration/students/student-qualifications"
    STUDENT_EXPERIENCE_PREFIX = "/api/manage/registration/students/student-work-experience"
    STUDENT_PROFILE_DOC_UPLOAD_PREFIX = "/api/manage/registration/students/student-uploads"
    REGISTRATION_B_PREFIX = "/api/manage/registration_b/students"
    REGISTRATION_C_PREFIX = "/api/manage/registration_c/students"
    REGISTRATION_B_TEACHER_PREFIX = "/api/manage/registration_b/teachers"
    REGISTRATION_B_NON_ACADEMIC_PREFIX = "/api/manage/registration_b/non-academic-members"
    REGISTRATION_B_NON_ACADEMIC_UPLOADS_PREFIX = "/api/manage/registration_b/non-academic-uploads"
    STUDENT_ADDRESS_PREFIX = "/api/manage/registration/student-addresses"
    REGISTRATION_LIMIT_PREFIX = "/api/manage/registration/limits"
    CGC_UPLOADS_PREFIX = "/api/manage/registration/cgc_uploads"
    REGISTRATION_B_UPLOADS_PREFIX = "/api/manage/registration_b/uploads"
    REGISTRATION_C_UPLOADS_PREFIX = "/api/manage/registration_c/uploads"
    REGISTRATION_B_TEACHER_UPLOADS_PREFIX = "/api/manage/registration_b/teacher-uploads"

    # settings schema blueprints
    CITY_BLUEPRINT = "city"
    COUNTRY_BLUEPRINT = "country"
    GENDER_BLUEPRINT = "gender"
    IDTYPE_BLUEPRINT = "idTypes"
    ADDRESS_TYPE_BLUEPRINT = "address_type"
    NATIONALITY_TYPE_BLUEPRINT = "nationality_type"
    QUALIFICATION_TYPE_BLUEPRINT = "qualification_type"
    DOCUMENT_TYPE_BLUEPRINT = "document_type"
    DESIGNATION_BLUEPRINT = "designation"
    GRADE_BLUEPRINT = "grade"
    EMPLOYMENT_BLUEPRINT = "employment"
    EDUCATION_BLUEPRINT = "education"
    MODE_BLUEPRINT = "mode"
    AUTHOR_BLUEPRINT = "author"
    AUTHOR_TYPE_BLUEPRINT = 'author_type'
    CHAPTER_BLUEPRINT = "chapter"
    SOURCE_BLUEPRINT = "source"
    DIFFICULTY_BLUEPRINT = "difficulty"
    ENROLLMENT_STATUS_BLUEPRINT = "enrollment_status"
    SUBJECT_BLUEPRINT = "subject"
    LANGUAGE_BLUEPRINT = "language"
    PRIVILEGE_BLUEPRINT = "privilege"
    TERM_BLUEPRINT = "term"
    YEAR_BLUEPRINT = "year"
    NODE_GROUP_BLUEPRINT = "node_group"
    NODE_GROUP_HIERARCHY_BLUEPRINT = "node_group_hierarchy"
    NODE_GROUP_DYNAMIC_BLUEPRINT = "dynamic_node_group"
    PROVINCE_BLUEPRINT = "province"
    STATUS_BLUEPRINT = "status"
    STATUS_TYPE_BLUEPRINT = "status_type"
    STUDENT_ADDRESS_TYPE_BLUEPRINT = "student_address_type"
    TITLE_BLUEPRINT = "title"
    CAL_EVENT_TYPE_BLUEPRINT = "calendar_event_type"
    PAYMENT_METHOD_BLUEPRINT = "payment_method"
    ANNOUNCEMENT_TOPIC_BLUEPRINT = "announcement_topic"
    REQUEST_EXPIRATION_BLUEPRINT = "request_expiration"
    REPORT_TITLE_BLUEPRINT = "report_title"
    TEACHER_OVERALL_COMMENT_BLUEPRINT = "teacher_overall_comment"
    PROMO_CODE_BLUEPRINT = "promo_code"
    ACCEPT_TERM_BLUEPRINT = "accept_term"

    # settings schema endpoint prefixes
    COUNTRY_PREFIX = "/api/manage/countries"
    CITY_PREFIX = "/api/manage/cities"
    PROVINCE_PREFIX = "/api/manage/provinces"
    STATUS_TYPE_PREFIX = "/api/manage/status-types"
    STATUS_PREFIX = "/api/manage/statuses"
    GENDER_PREFIX = "/api/manage/genders"
    DESIGNATION_PREFIX = "/api/manage/designations"
    ID_TYPE_PREFIX = "/api/manage/id-types"
    NATIONALITY_TYPE_PREFIX = "/api/manage/nationality-types"
    ADDRESS_TYPE_PREFIX = "/api/manage/address-types"
    DOCUMENT_TYPE_PREFIX = "/api/manage/document-types"
    QUALIFICATION_TYPE_PREFIX = "/api/manage/qualification-types"
    STUDENT_ADDRESS_TYPE_PREFIX = "/api/manage/student-address-types"
    TITLE_PREFIX = "/api/manage/titles"
    CAL_EVENT_TYPE_PREFIX = "/api/manage/cal-event-types"
    PAYMENT_METHOD_PREFIX = "/api/manage/payment-methods"
    ANNOUNCEMENT_TOPIC_PREFIX = "/api/manage/announcement-topics"
    GRADE_PREFIX = "/api/manage/grades"
    AUTHOR_PREFIX = "/api/manage/authors"
    AUTHOR_TYPE_PREFIX = "/api/manage/author-types"
    CHAPTER_PREFIX = "/api/manage/chapters"
    SOURCE_PREFIX = "/api/manage/sources"
    DIFFICULTY_PREFIX = "/api/manage/difficulties"
    SUBJECT_PREFIX = "/api/manage/subjects"
    LANGUAGE_PREFIX = "/api/manage/languages"
    PRIVILEGE_PREFIX = "/api/manage/privileges"
    TERM_PREFIX = "/api/manage/terms"
    YEAR_PREFIX = "/api/manage/years"
    NODE_GROUP_PREFIX = "/api/manage/node-groups"
    NODE_GROUP_HIERARCHY_PREFIX = "/api/manage/node-groups/hierarchy"
    NODE_GROUP_DYNAMIC_PREFIX = "/api/manage/dynamic-node-groups/"
    REQUEST_EXPIRATION_PREFIX = "/api/manage/request-expirations"
    MODE_PREFIX = "/api/manage/modes"
    EDUCATION_PREFIX = "/api/manage/education"
    EMPLOYMENT_PREFIX = "/api/manage/employment"
    PROMO_CODE_PREFIX = "/api/manage/promo_code"
    ACCEPT_TERM_PREFIX = "/api/manage/user/accept-terms"
    ENROLLMENT_STATUS_PREFIX = "/api/manage/enrollment-status"
    
    #learn prefix
    LEARN_DOCUMENT_TYPE_PREFIX = "/api/manage/learn/document-types"
    LEARN_DOCUMENT_TOPIC_PREFIX = "/api/manage/learn/document-topics"
    LEARN_CONTENT_PREFIX = "/api/manage/learn/contents"
    LEARN_DOCUMENT_PREFIX = "/api/manage/learn/documents"

    # config schema blue prints
    APP_CONFIG_BLUEPRINT = "AppConfig"

    # config schema endpoint prefixes
    APP_CONFIG_PREFIX = "/api/app-config/"

    # subscription schema blueprints
    LEVEL_BLUEPRINT = "level"
    TYPE_BLUEPRINT = "type"
    CURRENCY_TYPE_BLUEPRINT = "currency_type"
    CREDIT_PRICE_BLUEPRINT = "credit_price"
    CREDIT_BLUEPRINT = "credit"
    CREDIT_CATEGORY_BLUEPRINT = "credit_category"
    CREDIT_CATEGORY_STATUS_BLUEPRINT = "credit_category_status"
    PURCHASE_METHOD_BLUEPRINT = "purchase_method"
    LEVEL_GRADE_BLUEPRINT = "level_grade"
    LEVEL_PRICE_BLUEPRINT = "level_price"
    TRANSACTION_BLUEPRINT = "transaction"
    EXAM_TRANSACTION_BLUEPRINT = "examTransaction"
    EXAM_CREDIT_BLUEPRINT = "examCredit"
    STRIPE_PG_BLUEPRINT = "stripe_pg"
    COMBANK_PG_BLUEPRINT = "combank_pg"
    COMBANK_EXAM_PG_BLUEPRINT = "combank_exam_pg"
    CREDIT_PACKAGE_BLUEPRINT = "credit_package"
    CREDIT_PACKAGE_PRICE_BLUEPRINT = "credit_package_price"

    # subscription schema endpoint prefixes
    LEVEL_PREFIX = "/api/manage/subscription/levels"
    TYPE_PREFIX = "/api/manage/subscription/types"
    CREDIT_PREFIX = "/api/manage/subscription/credits"
    LEVEL_GRADE_PREFIX = "/api/manage/subscription/level-grades"
    LEVEL_PRICE_PREFIX = "/api/manage/subscription/level-prices"
    TRANSACTION_PREFIX = "/api/manage/subscription/transactions"
    STRIPE_PG_PREFIX = "/api/manage/subscription/stripe-pg"
    COMBANK_PG_PREFIX = "/api/manage/subscription/combank-pg"

    # assessment subscription schema endpoint prefixes
    CURRENCY_TYPE_PREFIX = "/api/manage/assessment-subscription/currency-types"
    CREDIT_PRICE_PREFIX = "/api/manage/assessment-subscription/credit-prices"
    EXAM_CATEGORY_PREFIX = "/api/manage/assessment-subscription/exam-categories"
    CREDIT_CATEGORY_PREFIX = "/api/manage/assessment-subscription/credit-categories"
    PURCHASE_METHOD_PREFIX = "/api/manage/assessment-subscription/purchase-methods"
    CREDIT_CATEGORY_STATUS_PREFIX = "/api/manage/assessment-subscription/credit-category-statuses"
    EXAM_TRANSACTION_PREFIX = "/api/manage/assessment-subscription/exam-transactions"
    EXAM_CREDIT_PREFIX = "/api/manage/assessment-subscription/exam-credits"
    EXAM_CREDIT_PACKAGE_PREFIX = "/api/manage/assessment-subscription/credit-packages"
    EXAM_CREDIT_PACKAGE_PRICE_PREFIX = "/api/manage/assessment-subscription/credit-package-price"
    COMBANK_EXAM_PG_PREFIX = "/api/manage/assessment-subscription/combank_exam_pg"

    # user_management schema related blueprints
    UM_STUDENT_USER_BLUEPRINT = "umstudentusers"
    UM_STUDENT_USER_ROLE_BLUEPRINT = "umstudentuserroles"
    UM_STAFF_USER_BLUEPRINT = "umstaffusers"
    UM_STAFF_USER_ROLE_BLUEPRINT = "umstaffuserroles"
    ROLE_BLUEPRINT = "role"
    USER_TYPE_BLUEPRINT = "usertype"

    # user_management schema related endpoint prefixes
    STUDENT_USER_PRIFIX = "/api/user/students"
    STUDENT_USER_ROLE_PRIFIX = "/api/user/student/roles"
    STAFF_USER_PREFIX = "/api/user/staffs"
    STAFF_USER_ROLE_PRIFIX = "/api/user/staff/roles"
    ROLE_PRIFIX = "/api/user/roles"
    STUDENT_USER_PREFIX = "/api/user/students"
    STUDENT_USER_ROLE_PREFIX = "/api/user/student/roles"
    ROLE_PREFIX = "/api/user/roles"
    USER_TYPE_PREFIX = "/api/user/types"

    # question schema related blueprints
    QUESTION_BLUEPRINT = "question"
    QUESTION_SEARCH_BLUEPRINT = "question_search"
    QUESTION_CATEGORY_BLUEPRINT = "question_category"
    QUESTION_TYPE_BLUEPRINT = "question_question_type"
    QUESTION_ANSWER_TYPE_BLUEPRINT = "question_answer_type"
    QUESTION_PASSAGE_TYPE_BLUEPRINT = "question_passage_type"
    QUESTION_PASSAGE_BLUEPRINT = "question_passage"
    QUESTION_SOURCE_BLUEPRINT = "question_source"
    QUESTION_SHARE_BLUEPRINT = "question_share"

    # question schema related endpoint prefixes
    QUESTION_PREFIX = "/api/questions"
    QUESTION_SEARCH_PREFIX = "/api/questions/search"
    QUESTION_SHARE_PREFIX = "/api/question/shares"
    QUESTION_CATEGORY_PREFIX = "/api/question/categories"
    QUESTION_TYPE_PREFIX = "/api/question/types"
    QUESTION_ANSWER_TYPE_PREFIX = "/api/question/answer/types"
    QUESTION_PASSAGE_TYPE_PREFIX = "/api/question/passage/types"
    QUESTION_PASSAGE_PREFIX = "/api/question/passages"
    QUESTION_SOURCE_PREFIX = "/api/question/sources"
    
    # crm schema related endpoint prefixes
    CRM_PREFIX = "/api/manage/crm-main"
    CRM_UPLOADS_PREFIX = "/api/manage/crm/uploads"
    CRM_FIELD_LIST_PREFIX = "/api/manage/crm/field-list"
    CRM_LIST_ITEM_PREFIX = "/api/manage/crm/list-item"

    # assessment schema related blueprints
    ASSESSMENT_ATTEMPT_BLUEPRINT = "assessment_attempt"
    ASSESSMENT_SCHEDULE_UNIT_BLUEPRINT = "assessment_schedule_unit"
    ASSESSMENT_STATUS_BLUEPRINT = "assessment_status"
    ASSESSMENT_TERMS_CONDITIONS_BLUEPRINT = "assessment_term_condition"
    ASSESSMENT_CATEGORY_BLUEPRINT = "assessment_category"
    EXAM_CATEGORY_BLUEPRINT = "exam_category"
    ASSESSMENT_BLUEPRINT = "assessment"
    ASSESSMENT_ASSESSOR_BLUEPRINT = "assessment_assessor"
    ASSESSMENT_SCHEDULE_BLUEPRINT = "assessment_schedule"
    ASSESSMENT_QUESTION_BLUEPRINT = "assessment_question"
    ASSESSMENT_AUTOSHUFFLE_BLUEPRINT = "assessment_autoshuffle"
    ASSESSMENT_PROGRAM_BLUEPRINT = "assessment_program"
    NOTATION_BLUEPRINT = "notation"

    # assessment schema related endpoint prefixes
    ASSESSMENT_PREFIX = "/api/assessments"
    ASSESSMENT_SCHEDULE_PREFIX = "/api/assessment/schedules"
    ASSESSMENT_ASSESSOR_PREFIX = "/api/assessment/assessors"
    ASSESSMENT_QUESTION_PREFIX = "/api/assessment/questions"
    ASSESSMENT_AUTOSHUFFLE_PREFIX = "/api/assessment/autoshuffle-mcqs"
    ASSESSMENT_PROGRAM_PREFIX = "/api/assessment/programs"
    ASSESSMENT_CATEGORY_PREFIX = "/api/assessment/categories"
    ASSESSMENT_ATTEMPT_PREFIX = "/api/assessment/attempts"
    ASSESSMENT_SCHEDULE_UNIT_PREFIX = "/api/assessment/schedule/units"
    ASSESSMENT_STATUS_PREFIX = "/api/assessment/statuses"
    ASSESSMENT_TERMS_CONDITIONS_PREFIX = "/api/assessment/terms-and-conditions/"
    NOTATION_PREFIX = "/api/assessment/notations/"

    # candidate schema related blueprints
    CANDIDATE_BLUEPRINT = "candidate"
    CANDIDATE_EXAM_BLUEPRINT = "candidate_exam"
    CANDIDATE_ANSWER_BLUEPRINT = "candidate_answer"
    TEACHER_GRADE_BLUEPRINT = "teacher_grade"
    CANDIDATE_GRADE_REPORT_BLUEPRINT = "candidate_grade_report"
    CANDIDATE_GRADE_SCALE_BLUEPRINT = 'candidate_grade_scale'
    TEACHER_GRADE_REPORT_BLUEPRINT = "teacher_grade_report"

    # candidate schema related endpoint prefixes
    CANDIDATE_PREFIX = "/api/candidates"
    CANDIDATE_EXAM_PREFIX = "/api/candidate/exams"
    CANDIDATE_ANSWER_PREFIX = "/api/candidate/answers"
    CANDIDATE_GRADE_REPORT_PREFIX = "/api/candidate/grade/reports"
    CANDIDATE_GRADE_SCALE_PREFIX = "/api/candidate/grade/scales"
    TEACHER_GRADE_PREFIX = "/api/candidate/teacher-grade"
    TEACHER_GRADE_REPORT_PREFIX ="/api/candidate/teacher-grade/reports" 
    
    # crm schema related endpoint prefixes
    CRM_PREFIX = "/api/manage/crm-main"
    CRM_UPLOADS_PREFIX = "/api/manage/crm/uploads"
    CRM_FIELD_LIST_PREFIX = "/api/manage/crm/field-list"
    CRM_LIST_ITEM_PREFIX = "/api/manage/crm/list-item"
    
    # zoom schema related endpoint prefixes
    ZOOM_MEETING_PREFIX = "/api/manage/zoom-events"

    # logs schema blueprint
    LOG_BLUEPRINT = "logs"
    
    # crm schema blueprint
    CRM_BLUEPRINT = "crm"
    CRM_FIELD_LIST_BLUEPRINT = "crm_field_list"
    CRM_LIST_ITEM_BLUEPRINT = "crm_list_item"

    # logs schema related endpoint prefix
    LOG_PRIFIX = "/api/manage/logs"

    # Template blueprint
    TEMPLATE_BLUEPRINT = "template"
    
    # Template prifix
    TEMPLATE_PREFIX = "/api/manage/template"
    
    # Teacher payment prifix
    TEACHER_PAYMENT_PREFIX = "/api/manage/teacher_payment"
    
    # Demo email send
    DEMO_EMAIL_BLUEPRINT = "/api/demo_email"

    # config schema bluerprints
    TENANT_BLUEPRINT = "tenants"
    GLOBAL_PARAMETER_BLUEPRINT = "global_parameters"
    TENANT_PARAMETER_BLUEPRINT = "tenant_parameters"
    TENANT_LOGO_BLUEPRINT = "tenant_logos"

    # config schema endpoint prefixes
    TENANT_PREFIX = "/api/manage/config/tenants"
    GLOBAL_PARAMETER_PREFIX = "/api/manage/config/global-parameters"
    TENANT_PARAMETER_PREFIX = "/api/manage/config/tenant-parameters"
    TENANT_LOGO_PREFIX = "/api/manage/config/tenant-logos"

    #academic schema blueprints
    INSTITUTION_BLUEPRINT = "institution_api"
    FACULTY_BLUEPRINT = "faculty_api"
    DEPARTMENT_BLUEPRINT = "department_api"
    PROGRAM_TYPE_BLUEPRINT = "program_type_api"
    LEVEL_TYPE_BLUEPRINT = "level_type_api"
    LEVEL_BLUEPRINT = "level_api"
    PROGRAM_BLUEPRINT = "program_api"
    COURSE_BLUEPRINT = "course_api"
    BATCH_BLUEPRINT = "batch_api"
    SEMESTER_BLUEPRINT = "semester_api"
    MODULE_BLUEPRINT = "module_api"
    LESSON_BLUEPRINT = "lesson_api"
    REQUIREMENT_TYPE_BLUEPRINT = "requirement_type_api"
    REQUIREMENT_BLUEPRINT = "requirement_api"
    PROGRAM_COURSE_BLUEPRINT = "program_course_api"
    COURSE_MODULE_BLUEPRINT = "course_module_api"
    OFFERED_COURSE_BLUEPRINT = "offered_course_api"
    OFFERED_PROGRAM_BLUEPRINT = "offered_program_api"
    PROGRAM_REGISTRATION_BLUEPRINT = "program_registration_api"
    COURSE_ENROLLMENT_BLUEPRINT = "course_enrollment_api"

    #academic schema related endpoint prefixes
    INSTITUTION_PREFIX = "/api/manage/academic/institutions"
    FACULTY_PREFIX = "/api/manage/academic/faculties"
    DEPARTMENT_PREFIX = "/api/manage/academic/departments"
    PROGRAM_TYPE_PREFIX = "/api/manage/academic/program-types"
    LEVEL_TYPE_PREFIX = "/api/manage/academic/level-types"
    LEVEL_PREFIX = "/api/manage/academic/levels"
    PROGRAM_PREFIX = "/api/manage/academic/programs"
    COURSE_PREFIX = "/api/manage/academic/courses"
    BATCH_PREFIX = "/api/manage/academic/batches"
    SEMESTER_PREFIX = "/api/manage/academic/semesters"
    MODULE_PREFIX = "/api/manage/academic/modules"
    LESSON_PREFIX = "/api/manage/academic/lessons"
    REQUIREMENT_TYPE_PREFIX = "/api/manage/academic/requirement-types"
    REQUIREMENT_PREFIX = "/api/manage/academic/requirements"
    PROGRAM_COURSE_PREFIX = "/api/manage/academic/program-courses"
    COURSE_MODULE_PREFIX = "/api/manage/academic/course-modules"
    OFFERED_COURSE_PREFIX = "/api/manage/academic/offered-courses"
    OFFERED_PROGRAM_PREFIX = "/api/manage/academic/offered-programs"
    PROGRAM_REGISTRATION_PREFIX = "/api/manage/academic/program-registrations"
    COURSE_ENROLLMENT_PREFIX = "/api/manage/academic/course-enrollments"

    #stu fin schema blueprints
    PRICE_CONFIG_BLUEPRINT = "price_config_api"
    INSTALLMENT_TYPE_BLUEPRINT = "installment_type_api"
    PAYMENT_PLAN_BLUEPRINT = "payment_plan_api"
    PAYMENT_PLAN_PRICE_BLUEPRINT = "payment_plan_price_api"
    PAYMENT_PRICE_PLAN_BLUEPRINT = "payment_price_plan_api"
    PRICE_BLUEPRINT = "price_api"
    CURRENCY_BLUEPRINT = "currency_type_api"
    FEE_TYPE_BLUEPRINT = "fee_type_api"

    # fee schema related endpoint prefixes
    PRICE_CONFIG_PREFIX = "/api/manage/fee/price-configs"
    INSTALLMENT_TYPE_PREFIX = "/api/manage/fee/installment-types"
    PAYMENT_PLAN_PREFIX = "/api/manage/fee/payment-plans"
    FEE_TYPE_PREFIX = "/api/manage/fee/fee-types"
    PAYMENT_PLAN_PRICE_PREFIX = "/api/manage/fee/payment-plan-prices"
    PAYMENT_PRICE_PLAN_PREFIX = "/api/manage/fee/payment-price-plans"
    PRICE_PREFIX = "/api/manage/fee/prices"
    CURRENCY_PREFIX = "/api/manage/fee/currency-types"

    #stu fin schema related endpoint prefixes
    INVOICE_PREFIX = "/api/manage/fee/invoices"
    STU_PAYMENT_PREFIX = "/api/manage/fee/payments"
    PAYMENT_PLAN_ASSIGNMENT_PREFIX = "/api/manage/fee/plan-assignments"
    PAYMENT_SCHEDULE_PREFIX = "/api/manage/fee/payment-schedules"
    
    #stu fin schema related blueprints
    STU_PAYMENT_BLUEPRINT = "stu_payment"
    INVOICE_BLUEPRINT = "invoice"
    PAYMENT_PLAN_ASSIGNMENT_BLUEPRINT = "payment_plan_assignment"
    PAYMENT_SCHEDULE_BLUEPRINT = "payment_schedule"

    # Role base access control
    RBAC_PREFIX = "/api/manage/rbac"
    RBAC_BLUEPRINT = "rbac"

    # audit log
    AUDIT_LOG_BLUEPRINT = "audit_log"
    AUDIT_LOG_PREFIX = "/api/manage/audit-log"

class Enums:
    # common
    ACTIVE = "Active"
    PENDING = "Pending"
    SUSPENDED = "Suspended"
    ROOT_NODE_ID = 100
    SUPER_ADMIN_ID = 1
    SUPER_ADMIN_TABLE_ID = 1
    PARENT_TABLE_ID = 3
    STUDENT_TABLE_ID = 2
    TEACHER_TABLE_ID = 10
    ACTIVE_STATUS_ID = 1

    # user_management schema
    ROLE_CREATE = "Role Create"
    ROLE_UPDATE = "Role Update"
    ROLE_DELETE = "Role Delete"

    USER_TYPE_CREATE = "User Type Create"
    USER_TYPE_UPDATE = "User Type Update"
    USER_TYPE_DELETE = "User Type Delete"

    STUDENT_USER_CREATE = "Student User Create"
    STUDENT_USER_CREATE_BULK = "Student User Create Bulk"
    STUDENT_USER_UPDATE = "Student User Update"
    STUDENT_USER_AGREEMENT_STATUS_UPDATE = "Student User Agreement Status Update"
    STUDENT_USER_DELETE = "Student User Delete"

    PARENT_GROUP_CREATE = "Parent Group Create"
    PARENT_GROUP_LINK_CREATE = "Parent Group Link Create"

    STAFF_USER_CREATE = "Staff User Create"
    STAFF_USER_UPDATE = "Staff User Update"
    STAFF_USER_AGREEMENT_STATUS_UPDATE = "Staff User Agreement Status Update"
    STAFF_USER_DELETE = "Staff User Delete"

    STUDENT_USER_ROLE_CREATE = "Student User Role Create"
    STUDENT_USER_ROLE_CREATE_BULK = "Student User Role Create Bulk"
    STUDENT_USER_ROLE_UPDATE = "Student User Role Update"
    STUDENT_USER_ROLE_DELETE = "Student User Role Delete"

    STAFF_USER_ROLE_CREATE = "Staff User Role Create"
    STAFF_USER_ROLES_CREATE_BULK = "Staff User Roles Create Bulk"
    STAFF_USER_ROLE_UPDATE = "Staff User Role Update"
    STAFF_USER_ROLE_DELETE = "Staff User Role Delete"

    USER_ACCEPT_TERMS_CREATE = "User Accept Terms Create"
    USER_ACCEPT_TERMS_UPDATE = "User Accept Terms Update"

    # assessment schema
    GRADED = "Graded"
    NOT_GRADED = "Not_Graded"

    ASSESSMENT_DETAILS_UPDATE = "Assessment updated"
    ASSESSMENT_SHCEDULE_UPDATE = "Assessment Schedule updated"

    ASSESSMENT_TERMS_AND_CONDITIONS_CREATE = "Assessment Terms and Conditions Create"
    ASSESSMENT_TERMS_AND_CONDITIONS_BULK_UPDATE = "Assessment Terms and Conditions Bulk Update"

    DELETE_ASSESSOR = "Deleted assessor"
    ADD_ASSESSOR = "Added assessor"
    ADD_CHIEF_ASSESSOR = "Added chief assessor"

    ASSESSMENT_AUTOSHUFFLE_QUESTIONS_ENABLE = "Assessment questions autoshuffle enabled"
    ASSESSMENT_AUTOSHUFFLE_QUESTIONS_UPDATE = "Updated assessment questions autoshuffle"

    ASSESSMENT_PROGRAM_CREATE = "Added new assessment program"
    ASSESSMENT_PROGRAM_UPDATE = "Updated assessment program"
    ASSESSMENT_PROGRAM_DELETE = "Deleted assessment program"

    QUESTION_ADD_TO_ASSESSMENT = "Question added to assessment"
    QUESTIONS_BULK_ADD_TO_ASSESSMENT = "Questions bulk added to assessment"
    QUESTION_REMOVE_FROM_ASSESSMENT = "Removed question from assessment"
    QUESTION_MARKS_OR_POSITION_UPDATE = "Updated marks/position of assessment question"

    ASSESSMENT_CREATE = "Create new assessment"
    ASSESSMENT_DELETE = "Deleted assessment"
    ASSESSMENT_SCHEDULE_CREATE = "Added assessment schedule"
    ASSESSMENT_FINALIZE = "Finalized assessment"
    ASSESSMENT_RESET_READY = "Assessment reset to Ready"
    ASSESSMENT_SET_FOR_REVIEW = "Set Assessment For Review"
    ASSESSMENT_PUBLISH = "Published Assessment"
    ASSESSMENT_UNPUBLISH = "Unpublished Assessment"
    ASSESSMENT_RETIRE = "Retired Assessment"
    ASSESSMENT_MAKE_EDIT = "Assessment made editable"

    ASSESSMENT_CATEGORY_CREATE = "Added new assessment category"
    ASSESSMENT_CATEGORY_UPDATE = "Updated assessment category"
    ASSESSMENT_CATEGORY_DELETE = "Deleted assessment category"

    EXAM_CATEGORY_CREATE = "Added new exam category"
    EXAM_CATEGORY_UPDATE = "Updated exam category"
    EXAM_CATEGORY_DELETE = "Deleted exam category"

    ASSESSMENT_ATTEMPT_CREATE = "Added new assessment attempt"
    ASSESSMENT_ATTEMPT_UPDATE = "Updated assessment attempt"
    ASSESSMENT_ATTEMPT_DELETE = "Deleted assessment attempt"

    ASSESSMENT_SCHEDULE_UNIT_CREATE = "Added new assessment schedule unit"
    ASSESSMENT_SCHEDULE_UNIT_UPDATE = "Updated assessment schedule unit"
    ASSESSMENT_SCHEDULE_UNIT_DELETE = "Deleted assessment schedule unit"

    ASSESSMENT_STATUS_CREATE = "Added new assessment status"
    ASSESSMENT_STATUS_UPDATE = "Updated assessment status"
    ASSESSMENT_STATUS_DELETE = "Deleted assessment status"

    NOTATION_CREATE = "Added new notation"
    NOTATION_UPDATE = "Updated notation"
    NOTATION_DELETE = "Deleted notation"
    
    #learn schema
    DOCUMENT_TYPE_UPDATE = "Updated document type"
    DOCUMENT_TYPE_CREATE = "Created document type"

    # question schema
    QUESTION_CREATE = "Create new question"
    QUESTION_UPDATE = "Updated question"
    QUESTION_DELETE = "Deleted question"

    QUESTION_SHARE_CREATE = "Created question share"
    QUESTION_SHARE_STOP = "Stopped question share"
    QUESTION_SHARE_DELETE = "Deleted question share"

    QUESTION_CATEGORY_CREATE = "Added new question category"
    QUESTION_CATEGORY_UPDATE = "Updated question category"
    QUESTION_CATEGORY_DELETE = "Deleted question category"

    QUESTION_SOURCE_CREATE = "Added new question source"
    QUESTION_SOURCE_UPDATE = "Updated question source"
    QUESTION_SOURCE_DELETE = "Deleted question source"

    QUESTION_TYPE_CREATE = "Added new question type"
    QUESTION_TYPE_UPDATE = "Updated question type"
    QUESTION_TYPE_DELETE = "Deleted question type"

    QUESTION_ANSWER_TYPE_CREATE = "Added new question answer type"
    QUESTION_ANSWER_TYPE_UPDATE = "Updated question answer type"
    QUESTION_ANSWER_TYPE_DELETE = "Deleted question answer type"

    QUESTION_PASSAGE_TYPE_CREATE = "Added new question passage type"
    QUESTION_PASSAGE_TYPE_UPDATE = "Updated question passage type"
    QUESTION_PASSAGE_TYPE_DELETE = "Deleted question passage type"

    QUESTION_PASSAGE_CREATE = "Added new question passage"
    QUESTION_PASSAGE_UPDATE = "Updated question passage"
    QUESTION_PASSAGE_DELETE = "Deleted question passage"

    # candidate schema
    CANDIDATE_ANSWER_UPDATE = "Updated candidate answer"
    CANDIDATE_ANSWER_DELETE = "Deleted candidate answer"
    CANDIDATE_ANSWER_GRADE = "Graded candidate answer"
    CANDIDATE_ANSWER_SELF_GRADE = "Self graded candidate answer"
    TEACHER_ANSWER_GRADE = "Teacher graded candidate answer"
    ASSESSOR_REMARKS_CREATE = "Added assessor remarks"

    CANDIDATE_GRADE_REPORT_FINALIZE = "Finalized candidate grade report"
    CANDIDATE_AUTO_GRADE_REPORT_FINALIZE = "Finalized candidate auto grade report"
    ALL_CANDIDATE_GRADE_REPORTS_FINALIZE = "Finalized all candidate grade reports"
    CANDIDATE_GRADE_REPORT_SELF_FINALIZE = "Self finalized candidate grade report"
    TEACHER_GRADE_REPORT_FINALIZE = "Teacher finalized candidate grade report"
    CANDIDATE_START_EXAM = "Candidate started the paper"
    CANDIDATE_FINISH_TEST = "Candidate finished the paper"
    CANDIDATE_VALIDATION_FAIL = "Candidate validation failed"
    CANDIDATE_VALIDATE = "Validated candidate"
    AUTOMATIC_FINISH_TEST = "Automatically finished the paper"

    CANDIDATE_GRADE_SCALE_CREATE = "Added new candidate grade scale"
    CANDIDATE_GRADE_SCALE_UPDATE = "Updated candidate grade scale"
    CANDIDATE_GRADE_SCALE_DELETE = "Delete candidate grade scale"

    CANDIDATE_CREATE = "Added new candidate"
    CANDIDATE_BULK_CREATE = "Added bulk candidates"
    CANDIDATE_UPDATE = "Updated candidate"
    CANDIDATE_DELETE = "Delete candidate"
    CANDIDATE_SCHEDULE_UPDATE = "Updated Candidate Schedule"
    CANDIDATE_SCHEDULE_BULK_UPDATE = "Updated Bulk Candidate Schedules"
    CANDIDATE_ATTEMPT_DATA_UPDATE = "Updated Candidate Attempt Data"
    CANDIDATE_ATTEMPT_BULK_UPDATE = "Updated Bulk Candidate Attempts"

    # about_us schema
    ABOUT_US_CREATE = "Added new about us details"
    ABOUT_US_UPDATE = "Updated about us details"

    # chat schema
    CHAT_CREATE = "Created new chat"

    # announcement schema
    ANNOUNCEMENT_CREATE = "Added new announcement"
    ANNOUNCEMENT_BULK_CREATE = "Added bulk announcements"
    ANNOUNCEMENT_DELETE = "Deleted announcement"
    NOTIFICATION_CREATE = "Added and sent new notification"

    # attendance schema
    ATTENDANCE_CREATE = "Added new attendance"
    ATTENDANCE_QR_CREATE = "Added new attendance QR"
    ATTENDANCE_DELETE = "Deleted progress catchup"

    # attribute schema
    ORGANIZATION_CREATE = "Added new organization"
    ORGANIZATION_UPDATE = "Updated organization details"

    # calendar schema
    CALENDAR_EVENT_CREATE = "Added new calendar event"
    CALENDAR_EVENT_UPDATE = "Updated calendar event"
    CALENDAR_EVENT_DELETE = "Deleted calendar event"

    # email_settings schema
    EMAIL_TEMPLATE_CREATE = "Added new email template"
    EMAIL_TEMPLATE_UPDATE = "Updated email template"
    EMAIL_TEMPLATE_DELETE = "Deleted email template"

    # enrollment schema
    STUDENT_ENROLLMENT_CREATE = "Added new student enrollment"
    TEACHER_ENROLLMENT_CREATE = "Added new teacher enrollment"
    STUDENT_ENROLLMENT_UPDATE = "Updated student enrollment"
    TEACHER_ENROLLMENT_UPDATE = "Updated teacher enrollment"
    STUDENT_ENROLLMENT_DELETED = "Enrollment student Deleted"
    TEACHER_ENROLLMENT_DELETED = "Enrollment teacher Deleted"

    # feedback schema
    FEEDBACK_CREATE = "Added new feedback"
    FEEDBACK_DELETE = "Deleted feedback"

    # public schema
    TABLE_LOG_CREATE = "Added new table log"
    TABLE_LOG_UPDATE = "Updated table log"
    TABLE_LOG_DELETE = "Deleted table log"
    TABLE_DISPLAY_FIELD_CREATE = "Added new table display field"
    TABLE_DISPLAY_FIELD_UPDATE = "Updated table display field"
    TABLE_DISPLAY_FIELD_DELETE = "Deleted table display field"
    TABLE_MAP_CREATE = "Added new table map"
    TABLE_MAP_UPDATE = "Updated table map"
    TABLE_MAP_DELETE = "Deleted table map"

    # h_tree schema
    FORM_ATTACHMENT_CREATE = "Added new form attachment"
    FORM_ATTACHMENT_UPDATE = "Updated form attachment"
    FORM_ATTACHMENT_DELETE = "Deleted form attachment"
    DROPDOWN_ON_FORM_CREATE = "Attached dropdown on form"
    DROPDOWN_ON_FORM_UPDATE = "Updated dropdown on form"
    DROPDOWN_ON_FORM_DELETE = "Removed dropdown on form"
    NODE_FORM_PRIVILEGE_CREATE_UPDATE = "Added or updated node form privilege"
    NODE_FORM_PRIVILEGE_DELETE = "Deleted node form privilege"
    NODE_PRIVILEGE_CREATE_UPDATE = "Added or updated node privilege"
    NODE_PRIVILEGE_DELETE = "Deleted node privilege"
    LINK_FORM_ATTACHMENT_CREATE = "Added new link form attachment"

    HIERARCHY_NODE_CREATE = "Added new hierarchy node"
    HIERARCHY_NODE_UPDATE = "Updated hierarchy node"
    HIERARCHY_NODE_DELETE = "Deleted hierarchy node"

    FORM_TYPE_CREATE = "Added new form type"
    FORM_TYPE_UPDATE = "Updated form type"
    FORM_TYPE_DELETE = "Deleted form type"

    FORM_LIST_CREATE = "Added new form list"
    FORM_LIST_UPDATE = "Updated form list"
    FORM_LIST_DELETE = "Deleted form list"

    # lms schema
    DOCUMENT_CREATE = "Added new document"
    DOCUMENT_TOPIC_CREATE = "Added new document"
    DOCUMENT_STUDENT_CREATE = "Added new student document"
    DEADLINE_CREATE = "Added new deadline"
    DOCUMENT_UPDATE = "Updated document"
    DOCUMENT_STUDENT_UPDATE = "Updated new student document"
    DEADLINE_UPDATE = "Updated deadline"
    DOCUMENT_DELETE = "Deleted document"
    
    # video schema
    VIDEO_CREATE = "Added new video"
    VIDEO_UPDATE = "Updated video"
    VIDEO_DELETE = "Deleted video"
    VIDEO_TOPIC_CREATE = "Added new video topic"

    # mark_sheet schema
    STUDENT_MARKS_BULK_CREATE = "Added new student marks bulk"
    STUDENT_MARKS_BULK_UPDATE = "Updated student marks bulk"
    MODULE_SUBJECT_CREATE = "Added new subject"
    MODULE_SUBJECT_BULK_CREATE = "Added new subjects bulk"
    OVERALL_COMMENT = "overall comment added success"
    
    #evaluate_a
    ITEM_CREATE = "Added new item"
    FORM_CREATE = "Added new Form setup"
    CHOICE_CREATE = "Added new Choice"

    # paper schema
    ENROLL_PAPER_PENDING = "Paper enrollment pending"
    ENROLL_PAPER_SUCCESS = "Paper enrollment success"
    ENROLL_PAST_PAPER_SUCCESS = "Past paper enrollment success"
    SELF_ENROLL_PAPER_SUCCESS = "Paper self enrollment success"
    DEBIT_ACCOUNT_CREDIT = "Account credit debited"
    PAPER_MAPPING_SUCCESS = "Paper mapping success"
    PAPER_MAPPING_BULK_SUCCESS = "Paper mapping bulk success"

    # payment schema
    PAYMENT_CREATE = "Added new payment"
    AMOUNT_CREATE = "Added new amount"
    AMOUNT_UPDATE = "Updated amount"
    DUE_DATE = "Updated due date"
    DISCOUNT_CREATE = "Added new discount"
    DISCOUNT_UPDATE = "Updated discount"

    # progress_catchup schema
    PROGRESS_CATCHUP_CREATE = "Added new progress catchup"
    PROGRESS_CATCHUP_DELETE = "Deleted progress catchup"
    PROGRESS_CATCHUP_UPDATE = "progress catchup End Date Updated"

    # quiz schema
    ASSESSMENT_QUIZ_MAPPING_SUCCESS = "Assessment quiz mapping success"
    ASSESSMENT_QUIZ_MAPPING_BULK_SUCCESS = "Assessment quiz mapping bulk success"

    # registration schema
    ADMIN_CREATE = "Added new admin"
    ADMIN_UPDATE = "Updated admin profile"
    TEACHER_CREATE = "Added new teacher"
    TEACHER_UPDATE = "Updated teacher profile"
    NON_ACADEMIC_CREATE = "Added new non academic member"
    NON_ACADEMIC_UPDATE = "Updated non academic member profile"
    INVITATION_CREATE = "Added new student invitation"
    PREREGISTRATION_CREATE = "Added new preregistration"
    INVITATION_UPDATE = "Updated invitation"
    PARENT_CREATE = "Added new parent"
    PARENT_UPDATE = "Updated parent profile"
    STUDENT_CREATE = "Added new student"
    STUDENT_UPDATE = "Updated student profile"
    STUDENT_ADDRESS_CREATE = "Added new student address"
    STUDENT_ADDRESS_UPDATE = "Updated student address"
    REGISTRATION_LIMIT_CREATE = "Added new registration limit"
    REGISTRATION_LIMIT_UPDATE = "Updated registration limit"
    STUDENT_LIMIT_UPDATE = "Updated student limit"
    SEND_VERIFICATION_EMAIL = "Sent verification email"
    INVITATION_REJECT = "Invitation rejected"
    INVITATION_APPROVE = "Invitation approved"
    TEACHER_HOUR_CAPTURE_ADD = "Added new teacher hour capture"

    # settings schema
    CITY_CREATE = "Added new city"
    CITY_UPDATE = "Updated city details"

    COUNTRY_CREATE = "Added new country"
    COUNTRY_UPDATE = "Updated country details"

    GENDER_CREATE = "Added new gender"
    GENDER_UPDATE = "Updated gender details"
    GENDER_DELETE = "Deleted gender"

    IDTYPE_CREATE = "Added new ID Type"
    IDTYPE_UPDATE = "Updated ID Type details"
    IDTYPE_DELETE = "Deleted ID Type" 

    DESIGNATION_CREATE = "Added new designation"
    DESIGNATION_UPDATE = "Updated designation"
    DESIGNATION_DELETE = "Deleted designation"

    GRADE_CREATE = "Added new grade"
    GRADE_UPDATE = "Updated grade details"
    GRADE_DELETE = "Deleted grade"
    
    EMPLOYMENT_CREATE = "Added new employment"
    EMPLOYMENT_UPDATE = "Updated employment details"
    EMPLOYMENT_DELETE = "Deleted employment"
    
    EDUCATION_CREATE = "Added new education"
    EDUCATION_UPDATE = "Updated education details"
    EDUCATION_DELETE = "Deleted education"
    
    MODE_CREATE = "Added new mode"
    MODE_UPDATE = "Updated mode details"
    MODE_DELETE = "Deleted mode"

    AUTHOR_CREATE = "Added new author"
    AUTHOR_UPDATE = "Updated author details"
    AUTHOR_DELETE = "Deleted author"

    AUTHOR_TYPE_CREATE = "Added new author type"
    AUTHOR_TYPE_UPDATE = "Updated author type details"
    AUTHOR_TYPE_DELETE = "Deleted author type"
    
    CHAPTER_CREATE = "Added new chapter"
    CHAPTER_UPDATE = "Updated chapter details"
    CHAPTER_DELETE = "Deleted chapter"

    SOURCE_CREATE = "Added new source"
    SOURCE_UPDATE = "Updated source details"
    SOURCE_DELETE = "Deleted source"

    SUBJECT_CREATE = "Added new subject"
    SUBJECT_UPDATE = "Updated subject details"
    SUBJECT_DELETE = "Deleted subject"

    DIFFICULTY_CREATE = "Added new difficulty"
    DIFFICULTY_UPDATE = "Updated difficulty details"
    DIFFICULTY_DELETE = "Deleted difficulty"

    LANGUAGE_CREATE = "Added new language"
    LANGUAGE_UPDATE = "Updated language details"
    LANGUAGE_DELETE = "Deleted language"

    PRIVILEGE_CREATE = "Added new privilege"
    PRIVILEGE_UPDATE = "Updated privilege details"
    PRIVILEGE_DELETE = "Deleted privilege"

    TERM_CREATE = "Added new term"
    TERM_UPDATE = "Updated term details"
    TERM_DELETE = "Deleted term"

    YEAR_CREATE = "Added new year"
    YEAR_UPDATE = "Updated year details"
    YEAR_DELETE = "Deleted year"

    NODE_GROUP_CREATE = "Added new node group"
    NODE_GROUP_UPDATE = "Updated node group details"
    NODE_GROUP_DELETE = "Deleted node group"

    PROVINCE_CREATE = "Added new province"
    PROVINCE_UPDATE = "Updated province details"

    STATUS_CREATE = "Added new status"
    STATUS_UPDATE = "Updated status details"

    STATUS_TYPE_CREATE = "Added new status type"
    STATUS_TYPE_UPDATE = "Updated status type details"

    STUDENT_ADDRESS_TYPE_CREATE = "Added new student address type"
    STUDENT_ADDRESS_TYPE_UPDATE = "Updated student address type details"
    STUDENT_ADDRESS_TYPE_DELETE = "Deleted student address type"
    STUDENT_ADDRESS_TYPE_DISPLAY_ORDER_SAVE = "Saved student address type display order"

    TITLE_CREATE = "Added new title"
    TITLE_UPDATE = "Updated title details"
    TITLE_DELETE = "Deleted title"

    CAL_EVENT_TYPE_CREATE = "Added new calendar event type"
    CAL_EVENT_TYPE_UPDATE = "Updated calendar event type details"
    CAL_EVENT_TYPE_DELETE = "Deleted calendar event type"

    PAYMENT_METHOD_CREATE = "Added new payment method"
    PAYMENT_METHOD_UPDATE = "Updated payment method details"
    PAYMENT_METHOD_DELETE = "Deleted payment method"

    ANNOUNCEMENT_TOPIC_CREATE = "Added new announcement topic"
    ANNOUNCEMENT_TOPIC_UPDATE = "Updated announcement topic details"
    ANNOUNCEMENT_TOPIC_DELETE = "Deleted announcement topic"

    STUDENT_REPORT_TITLE_CREATE = "Added new report title"
    STUDENT_REPORT_TITLE_UPDATE = "Updated report title details"
    STUDENT_REPORT_TITLE_DELETED = "Deleted report title"

    STUDENT_REPORT_SUBJECT_UPDATE = "Updated report subject details"
    ITEM_UPDATE = "Updated item details"
    STUDENT_REPORT_SUBJECT_DELETED = "Deleted report subject"
    ITEM_DELETED = "Deleted item"
    OVERALL_TEACHER_COMMENT_UPDATE = "Updated overall comment"
    OVERALL_TEACHER_COMMENT_DELETE = "Deleted overall comment"

    REQUEST_EXPIRATION_ENTRY_CREATE = "Added new request expiration entry"
    REQUEST_EXPIRATION_ENTRY_UPDATE = "Updated request expiration entry"

    NODE_GROUP_HIERARCHY_CREATE = "Added new node group hierarchy"
    NODE_GROUP_HIERARCHY_UPDATE = "Updated node group hierarchy details"
    NODE_GROUP_HIERARCHY_DELETE = "Deleted node group hierarchy"
    
    NODE_UPDATE = "Updated node details"

    # subscription schema
    FOREIGN_KEY_CONSTRAINT = "foreign key constraint"
    CREDIT_CREATE = "Added new credit"
    LEVEL_CREATE = "Added new level"
    LEVEL_UPDATE = "Updated level"
    LEVEL_DELETE = "Deleted level"
    TYPE_CREATE = "Added new type"
    TYPE_UPDATE = "Updated type"
    TYPE_DELETE = "Deleted type"
    LEVEL_GRADE_CREATE = "Added new level grade"
    LEVEL_GRADE_UPDATE = "Updated level grade"
    LEVEL_GRADE_DELETE = "Deleted level grade"
    LEVEL_PRICE_CREATE = "Added new level price"
    LEVEL_PRICE_UPDATE = "Updated level price"
    LEVEL_PRICE_DELETE = "Deleted level price"
    TRANSACTION_CREATE = "Added new transaction"
    COMBANK_CHECKOUT_SESSION_CREATE = "Created combank checkout session"
    STRIPE_CHECKOUT_SESSION_CREATE = "Created stripe checkout session"
    CREDIT_CATEGORY_CREATE = "Added new credit category"
    CREDIT_CATEGORY_UPDATE = "Updated credit category"
    CREDIT_CATEGORY_DELETE = "Deleted credit category"
    CURRENCY_TYPE_CREATE = "Added new currency type"
    CURRENCY_TYPE_UPDATE = "Updated currency type"
    CURRENCY_TYPE_DELETE = "Deleted currency type"
    CREDIT_PRICE_CREATE = "Added new one credit price"
    CREDIT_PRICE_UPDATE = "Updated one credit price"
    CREDIT_PRICE_DELETE = "Deleted one credit price"
    CREDIT_CATEGORY_STATUS_CREATE = "Added new credit category status"
    CREDIT_CATEGORY_STATUS_UPDATE = "Updated credit category status"
    CREDIT_CATEGORY_STATUS_DELETE = "Deleted credit category status"
    APP_CONFIG_CREATE = "Added new app config"
    APP_CONFIG_UPDATE = "Updated app config"
    APP_CONFIG_DELETE = "Deleted app config"
    PURCHASE_METHOD_CREATE = "Created purchase method"
    PURCHASE_METHOD_UPDATE = "Updated purchase method"
    PURCHASE_METHOD_DELETE = "Deleted purchase method"
    
    #assessment review/operation
    ASSIGN_ASSESSMENT_OPERATION = "Assigned for the assessment operation"
    ASSIGN_ASSESSMENT_REVIEW_OPERATION = "Assigned for the assessment review operation"
    FINISH_ASSESSMENT_OPERATION = "Finished the assessment operation"
    COMMENT_ADDED_FOR_ASSESSMENT_OPERATION = "New comment added for the assessment operation"
    COMMENT_ADDED_FOR_ASSESSMENT_QUESTION_REVIEW_OPERATION = "New comment added for the assessment question review operation"
    COMMENT_UPDATED_FOR_ASSESSMENT_REVIEW_OPERATION = "Commments updated for the assessment operation for mark as reviewed"
    CHANGED_THE_ASSIGNED_EMPLOYEE = "Changed the employee before starting the assessment operation"
    CHANGED_THE_ASSIGNED_REVIEWER = "Changed the reviewer before starting the review"
    FINISH_ASSESSMENT_REVIEW_OPERATION = "Finished the assessment review operation"
    FINALIZE_ASSESSMENT_REVIEW_OPERATION = "Published the paper after finalizing the review operation"
    SET_FOR_REVIEW_ASSESSMENT = "Set the assessment review"
    
    #config schema
    TENANT_CREATE = "Added new tenant"
    TENANT_UPDATE = "Updated tenant details"
    TENANT_DELETE = "Deleted tenant"

    GLOBAL_PARAMETER_CREATE = "Added new global parameter"
    GLOBAL_PARAMETER_UPDATE = "Updated global paramter details"
    GLOBAL_PARAMETER_DELETE = "Deleted global parameter"

    TENANT_PARAMETER_CREATE = "Added new tenant parameter"
    TENANT_PARAMETER_UPDATE = "Updated tenant parameter details"
    TENANT_PARAMETER_DELETE = "Deleted tenant parameter"

    TENANT_LOGO_CREATE = "Added new tenant logo"
    TENANT_LOGO_UPDATE = "Updated tenant logo details"
    TENANT_LOGO_DELETE = "Deleted tenant logo"

    #Log actions for academic schema
    INSTITUTION_CREATE = "Institution Created"
    INSTITUTION_UPDATE = "Institution Updated"
    INSTITUTION_DELETE = "Institution Deleted"

    FACULTY_CREATE = "Faculty Created"
    FACULTY_UPDATE = "Faculty Updated"
    FACULTY_DELETE = "Faculty Deleted"

    DEPARTMENT_CREATE = "Department Created"
    DEPARTMENT_UPDATE = "Department Updated"
    DEPARTMENT_DELETE = "Department Deleted"

    PROGRAM_TYPE_CREATE = "Program Type Created"
    PROGRAM_TYPE_UPDATE = "Program Type Updated"
    PROGRAM_TYPE_DELETE = "Program Type Deleted"

    LEVEL_TYPE_CREATE = "Level Type Created"
    LEVEL_TYPE_UPDATE = "Level Type Updated"
    LEVEL_TYPE_DELETE = "Level Type Deleted"

    LEVEL_CREATE = "Level Created"
    LEVEL_UPDATE = "Level Updated"
    LEVEL_DELETE = "Level Deleted"

    PROGRAM_CREATE = "Program Created"
    PROGRAM_UPDATE = "Program Updated"
    PROGRAM_DELETE = "Program Deleted"

    COURSE_CREATE = "Course Created"
    COURSE_UPDATE = "Course Updated"
    COURSE_DELETE = "Course Deleted"

    BATCH_CREATE = "Batch Created"
    BATCH_UPDATE = "Batch Updated"
    BATCH_DELETE = "Batch Deleted"

    SEMESTER_CREATE = "Semester Created"
    SEMESTER_UPDATE = "Semester Updated"
    SEMESTER_DELETE = "Semester Deleted"

    MODULE_CREATE = "Module Created"
    MODULE_UPDATE = "Module Updated"
    MODULE_DELETE = "Module Deleted"

    LESSON_CREATE = "Lesson Created"
    LESSON_UPDATE = "Lesson Updated"
    LESSON_DELETE = "Lesson Deleted"

    REQUIREMENT_TYPE_CREATE = "Requirement Type Created"
    REQUIREMENT_TYPE_UPDATE = "Requirement Type Updated"
    REQUIREMENT_TYPE_DELETE = "Requirement Type Deleted"

    REQUIREMENT_CREATE = "Requirement Created"
    REQUIREMENT_UPDATE = "Requirement Updated"
    REQUIREMENT_DELETE = "Requirement Deleted"

    PROGRAM_COURSE_CREATE = "Program-Course Created"
    PROGRAM_COURSE_UPDATE = "Program-Course Updated"
    PROGRAM_COURSE_DELETE = "Program-Course Deleted"

    COURSE_MODULE_CREATE = "Course-Module Created"
    COURSE_MODULE_UPDATE = "Course-Module Updated"
    COURSE_MODULE_DELETE = "Course-Module Deleted"

    OFFERED_COURSE_CREATE = "Offered Course Created"
    OFFERED_COURSE_UPDATE = "Offered Course Updated"
    OFFERED_COURSE_DELETE = "Offered Course Deleted"

    OFFERED_PROGRAM_CREATE = "Offered Program Created"
    OFFERED_PROGRAM_UPDATE = "Offered Program Updated"
    OFFERED_PROGRAM_DELETE = "Offered Program Deleted"

    #Log actions for stu fin schema
    PRICE_CONFIG_CREATE = "Price Config Created"
    PRICE_CONFIG_UPDATE = "Price Config Updated"
    PRICE_CONFIG_DELETE = "Price Config Deleted"

    INSTALLMENT_TYPE_CREATE = "Installment Type Created"
    INSTALLMENT_TYPE_UPDATE = "Installment Type Updated"
    INSTALLMENT_TYPE_DELETE = "Installment Type Deleted"

    FEE_TYPE_CREATE = "Fee Type Created"
    FEE_TYPE_UPDATE = "Fee Type Updated"
    FEE_TYPE_DELETE = "Fee Type Deleted"

    PAYMENT_PLAN_CREATE = "Payment Plan Created"
    PAYMENT_PLAN_UPDATE = "Payment Plan Updated"
    PAYMENT_PLAN_DELETE = "Payment Plan Deleted"

    PRICE_CREATE = "Price Created"
    PRICE_UPDATE = "Price Updated"
    PRICE_DELETE = "Price Deleted"

    PAYMENT_PLAN_PRICE_CREATE = "Payment Plan Price Created"
    PAYMENT_PLAN_PRICE_UPDATE = "Payment Plan Price Updated"
    PAYMENT_PLAN_PRICE_DELETE = "Payment Plan Price Deleted"

    PAYMENT_PRICE_PLAN_CREATE = "Payment Price Plan Created"
    PAYMENT_PRICE_PLAN_BULK_CREATE = "Payment Price Plans Created"
    PAYMENT_PRICE_PLAN_UPDATE = "Payment Price Plan Updated"
    PAYMENT_PRICE_PLAN_DELETE = "Payment Price Plan Deleted"

class Error:
    # Common
    BAD_REQUEST = {"error": "bad request"}
    MISSING_DATA = {"error": "Missing data!"}
    UNAUTHORIZED_ACTION = {"error": "unauthorized action"}
    INVALID_PARAMETER_VALUE = {
        "error": "Invalid parameter value. Please provide a valid integer value for 'node_mid' or 'limit' and 'offset'!"
    }
    INVALID_DATA_FIELDS = {"error": "Invalid data fields!"}
    USER_INACTIVE = {"error": "Inactive user"}
    
    YOU_DONT_HAVE_PRIVILAGE = "You don't have privileges to do this action!"
    METHOD_NOT_ALLOWED = "Method not allowed"

    NO_OF_ATTEMPTS_EXISTS = "No of attempts already exists!"
    ASSESSMENT_TITLE_EXISTS = "Assessment title already exists!"
    UNIT_EXISTS = "Unit already exists!"
    ASSESSMENT_STATUS_NAME_EXISTS = "Assessment status already exists!"
    NOTATION_TYPE_EXISTS = "Notation type already exists!"
    ASSESSMENT_DISPLAY_ORDER_EXISTS = "Assessment display order already exists!"
    AUTHOR_NAME_EXISTS = "Author name already exists!"
    AUTHOR_REFERENCE_ID_EXISTS = "Author reference ID already exists!"
    AUTHOR_TYPE_NAME_EXISTS = "Author type name already exists!"
    CATEGORY_NAME_EXISTS = "Category name already exists!"
    CATEGORY_SHORT_CODE_EXISTS = "Category short code already exists!"
    EXAM_CATEGORY_ALREADY_EXISTS = "Exam category name already exists!"
    EXAM_CATEGORY_SHORT_CODE_ALREADY_EXISTS = "Exam category short code already exists!"
    CHAPTER_NAME_EXISTS = "Chapter/module/unit name already exists!"
    DIFFICULTY_TYPE_NAME_EXISTS = "Difficulty type name already exists!"
    GRADE_NAME_EXISTS = "Grade name already exists!"
    GRADE_SHORT_CODE_EXISTS = "Grade short code already exists!"
    LANGUAGE_NAME_EXISTS = "Language name already exists!"
    LANGUAGE_SHORT_CODE_EXISTS = "Language short code already exists!"
    PRIVILEGE_NAME_EXISTS = "Privilege name already exists!"
    CANDIDATE_GRADE_EXISTS = "Grade already exists!"

    SOURCE_NAME_EXISTS = "Source name already exists!"
    SUBJECT_NAME_EXISTS = "Subject name already exists!"
    SUBJECT_SHORT_CODE_EXISTS = "Subject short code already exists!"
    TERM_NAME_EXISTS = "Term/Semester name already exists!"
    TERM_SHORT_CODE_EXISTS = "Term/Semester short code already exists!"
    YEAR_NAME_EXISTS = "Year name already exists!"
    QTYPE_NAME_EXISTS = "Type name already exists!"
    QUESTION_ANSWER_TYPE_NAME_EXISTS = "Answer type name already exists!"
    PASSAGE_TYPE_NAME_EXISTS = "Passage type name already exists!"
    PASSAGE_TITLE_EXISTS = "Passage title already exists!"

    EMAIL_EXISTS = "Email already exists!"
    STUDENT_EMAIL_EXISTS = "Student email already exists!"
    PARENT_EMAIL_EXISTS = "Parent/Guardian email already exists!"
    EMAIL_EXISTS_AS_TEACHER = "Email already exists as teacher!"
    EMAIL_EXISTS_AS_ADMIN = "Email already exists as admin!"
    CITY_NAME_EXISTS = "City name already exists!"
    COUNTRY_NAME_EXISTS = "Country name already exists!"
    PROVINCE_NAME_EXISTS = "Province name already exists!"
    GENDER_NAME_EXISTS = "Gender name already exists!"
    ADDRESS_TYPE_NAME_EXISTS = "Address type name already exists!"
    QUALIFICATION_TYPE_NAME_EXISTS = "Qualification type name already exists!"
    DOCUMENT_TYPE_NAME_EXISTS = "Document type name already exists!"
    ID_TYPE_NAME_EXISTS = "ID type name already exists!"
    NATIONALITY_TYPE_NAME_EXISTS = "Nationality type name already exists!"
    DESIGNATION_NAME_EXISTS = "Designation name already exists!"
    STATUS_NAME_EXISTS = "Stauts name already exists!"
    CGC_UPLOAD_TYPE_NAME_EXISTS = "Status name already exists!"
    STATUS_TYPE_NAME_EXISTS = "Status type name already exists!"
    STUDENT_ADDRESS_TYPE_NAME_EXISTS = "Student address type name already exists!"
    TITLE_NAME_EXISTS = "Title name already exists!"
    CAL_EVENT_TYPE_NAME_EXISTS = "Calendar event type already exists!"
    PAYMENT_METHOD_NAME_EXISTS = "Payment method already exists!"
    ANNOUNCEMENT_TOPIC_NAME_EXISTS = "Announcement topic already exists!"
    UPDATE_DB_TRANSACTION_FAILS = "Failed to update database transaction!"
    APP_CONFIG_ALREADY_EXISTS = "App config already exists!"
    FORM_TYPE_NAME_EXISTS = "Form type name already exists!"
    FORM_LIST_TITLE_EXISTS = "Form list title already exists!"
    TABLE_LOG_TABLE_NAME_EXISTS = "Table name already exists!"
    TABLE_LOG_DISPLAY_NAME_EXISTS = "Display name already exists!"
    TABLE_LOG_REF_ID_EXISTS = "Reference id already exists!"
    TABLE_DISPLAY_FIELD_NAME_EXISTS = "Table display field name already exists!"

    TENANT_NAME_EXISTS = "Tenant name already exists!"
    GLOBAL_PARAMETER_NAME_EXISTS = "Global parameter name already exists!"
    TENANT_LOGO_TITLE_EXISTS = "Tenant logo title already exists!"
    NODE_GROUP_TITLE_EXISTS = "Node group title already exists!"

    INSTITUTION_NAME_EXISTS = "Institution name already exists!"
    FACULTY_NAME_EXISTS = "Faculty name already exists!"
    DEPARTMENT_NAME_EXISTS = "Department name already exists!"
    PROGRAM_TYPE_NAME_EXISTS = "Program type name already exists!"
    LEVEL_TYPE_NAME_EXISTS = "Level type name already exists!"
    LEVEL_NAME_EXISTS = "Level name already exists!"
    PROGRAM_NAME_EXISTS = "Program name already exists!"
    COURSE_NAME_EXISTS = "Course name already exists!"
    BATCH_NAME_EXISTS = "Batch name already exists!"
    SEMESTER_NAME_EXISTS = "Semester name already exists!"
    MODULE_NAME_EXISTS = "Module name already exists!"
    LESSON_NAME_EXISTS = "Lesson name already exists!"
    REQUIREMENT_TYPE_NAME_EXISTS = "Requirement type name already exists!"
    REQUIREMENT_NAME_EXISTS = "Requirement name already exists!"
    PROGRAM_COURSE_EXISTS = "Program course already exists!"
    COURSE_MODULE_EXISTS = "Course module already exists!"
    OFFERED_COURSE_EXISTS = "Offered course already exists!"
    OFFERED_PROGRAM_EXISTS = "Offered program already exists!"

    PRICE_CONFIG_EXISTS = "Fee Configuration already exist for the selected group!"
    INSTALLMENT_TYPE_NAME_EXISTS = "Installment type name already exists!"
    FEE_TYPE_NAME_EXISTS = "Fee type name already exists!"
    PAYMENT_PLAN_EXISTS = "Payment plan already exists!"
    CURRENCY_TYPE_NAME_EXISTS = "Currency type already exists!"
    PRICE_EXISTS = "Price already exists!"
    PAYMENT_PLAN_PRICE_EXISTS = "Payment plan price already exists!"
    PAYMENT_PRICE_PLAN_EXISTS = "Payment price plan already exists!"

    # user_management schema
    INVALID_EMAIL = {"error": "invalid email"}
    INVALID_INPUT = {"error": "invalid input"}

    ROLE_EXISTS_WITH_NAME = {"error": "a role exists with the name"}
    ROLE_NOT_FOUND = {"error": "role not found!"}

    USER_NOT_FOUND = {"error": "user not found"}
    USER_ACCEPT_TERMS_NOT_FOUND = {"error": "user accept terms not found"}
    USER_ACCEPT_TERMS_EXISTS_WITH_LANGUAGE = {"error": "User accept terms already exists for the selected language!"}
    USER_IDS_NOT_FOUND = {"error": "user ids not found"}

    STUDENT_USER_NOT_FOUND = {"error": "student user not found"}
    STUDENT_USER_ROLE_NOT_FOUND = {"error": "student user role not found"}
    NO_STUDENT_USERS = {"error": "student users not found"}

    STAFF_USER_NOT_FOUND = {"error": "staff user not found"}
    STAFF_USER_ROLE_NOT_FOUND = {"error": "staff user role not found"}
    NO_STAFF_USERS = {"error": "staff users not found"}

    USER_EXISTS_WITH_EMAIL = {
        "error": "user already exist, please supply another email address"
    }
    USER_ROLE_EXISTS = {"error": "user role exists"}
    ROLE_EXISTS = "Role already exists!"
    ROLE_CODE_EXISTS = "Role code already exists!"
    ROLE_NAME_EXISTS = "Role name already exists!"
    USER_TYPE_EXISTS = "User type already exists!"
    USER_TYPE_NOT_FOUND = {"error": "user type not found"}
    USER_ALREADY_HAS_THIS_ROLE = {"error": "user already has this role"}
    RELATION_NOT_FOUND = {"error": "relation not found"}
    INVALID_DATA = {"error": "Invalid data for given fields"}

    # assessment and candidate schemas
    INVALID_CANDIDATE = {"error": "Invalid candidate ID"}
    NO_ASSESSMENT = {"error": "Assessment does not exist"}
    NO_MATCHING_ASSESSMENT = {"error": "Failed to create question! No matching assessment existing to add question!"}
    NO_ASSESSMENT_SCEHDULE = {"error": "Assessment is not scheduled yet"}
    NO_ASSESSMENT_ASSESSOR = {"error": "Assessment assessor does not exist!"}

    NO_ASSESSMENT_CHIEF_ASSESSOR = {
        "error": "Assessment chief assessor does not exist!"
    }
    NO_SCHEDULE = {"error": "Assessment schedule does not exist!"}
    NO_ASSESSMENT_TERMS_CONDITIONS = {"error": "Assessment terms and conditions not found"}
    ASSESSMENT_TERMS_CONDITIONS_EXISTS_WITH_LANGUAGE = {"error": "Assessment terms and conditions already exists for the selected language!"}
    NO_ASSESSMENT_PROGRAM = {"error": "Assessment program does not exist"}

    NO_CANDIDATE_ANSWER = {"error": "Candidate answer does not exist"}
    NO_CANDIDATE = {"error": "Candidate does not exist"}
    NO_CANDIDATE_ATTEMPT_DATA = {"error": "Candidate attempt data do not exist"}
    USER_ROLE_PERMISSION_DENIED = {
        "error": "Permission Denied!User role not found in the assessment"
    }

    UNEDITABLE_STATE = {"error": "Cannot edit assessment at this state!"}
    SOME_ERROR_OCCURRED = {"error": "Some error occured please try again"}
    NO_UPCOMING_ASSESSMENTS = {"error": "No upcoming assessments!"}

    ASSESSOR_ALREADY_EXISTS = {"error": "Assessment assessor already exists!"}
    CHIEF_ASSESSOR_ALREADY_EXISTS = {
        "error": "Assessment chief assessor already exists!"
    }

    ASSESSMENT_PROGRAM_CREATION_FAILS = {
        "error": "Assessment program creation failed.Provided data are invalid for the given fields!"
    }
    ASSESSMENT_PROGRAM_CREATION_FAILURE = {
        "error": "Assessment program creation failed. Some data fields are missing!"
    }

    ASSESSMENT_QUESTION_DELETE_PERMISSION_DENIED = {
        "error": "Permission denied. One or more questions were added by other assessors!"
    }
    ASSESSMENT_FINALIZE_PERMISSION_DENIED = {
        "error": "Permission denied. Only assessments with questions can be finalized!"
    }
    FINALIZE_ASSESSMENT_PERMISSION_DENIED = {
        "error": "Permission denied. Only chief assessor can finalize the assessment!"
    }

    CAN_NOT_CHANGE_PAPER = {
        "error": "Candidate/s have answered the assessment. Cannot change the paper!"
    }
    ASSESSMENT_SCHEDULE_EXISTS = {"error": "Assessment schedule already exists!"}
    ASSESSMENT_PROGRAM_CONTAINS_ASSESSMENTS = {
        "error": "Assessment program contains assessments"
    }

    # question schema
    NO_QUESTION = {"error": "Question does not exist!"}
    CAN_NOT_DELETE_QUESTION = {"error": "You cannot delete this question!"}
    NO_PERMISSION = {"error": "You do not have enough permission to view details!"}
    NO_QUESTION_SHARE_PERMISSION = {
        "error": "You do not have enough permission to share this question!"
    }
    CAN_NOT_REMOVE_EXISTING_QUESTION_SHARE = {
        "error": "Cannot remove non-existing shares!"
    }
    NO_SHARED_QUESTIONS = {"error": "No shared questions!"}
    CAN_NOT_LOAD_QUESTIONS = {"error": "Cannot load questions!"}

    # question meta data
    QUESTION_CATEGORY_EXISTS = {"error": "Question category already exists!"}
    NO_QUESTION_CATEGORY = {"error": "Question category does not exist!"}

    QUESTION_SOURCE_EXISTS = {"error": "Question source already exists!"}
    NO_QUESTION_SOURCE = {"error": "Question source does not exist!"}

    QUESTION_TYPE_EXISTS = {"error": "Question type already exists!"}
    NO_QUESTION_TYPE = {"error": "Question type does not exist!"}

    QUESTION_ANSWER_TYPE_EXISTS = {"error": "Question answer type already exists!"}
    NO_QUESTION_ANSWER_TYPE = {"error": "Question answer type does not exist!"}

    QUESTION_PASSAGE_TYPE_EXISTS = {"error": "Question passage type already exists!"}
    NO_QUESTION_PASSAGE_TYPE = {"error": "Question passage type does not exist!"}

    QUESTION_PASSAGE_EXISTS = {"error": "Question passage title already exists!"}
    NO_QUESTION_PASSAGE = {"error": "Question passage title does not exist!"}

    # assessment meta data
    ASSESSMENT_CATEGORY_EXISTS = {"error": "Assessment category already exists!"}
    NO_ASSESSMENT_CATEGORY = {"error": "Assessment category does not exist!"}

    EXAM_CATEGORY_EXISTS = {"error": "Exam category already exists!"}
    NO_EXAM_CATEGORY = {"error": "Exam category does not exist!"}

    ASSESSMENT_ATTEMPT_EXISTS = {"error": "Assessment attempt already exists!"}
    NO_ASSESSMENT_ATTEMPT = {"error": "Assessment attempt does not exist!"}

    ASSESSMENT_SCHEDULE_UNIT_EXISTS = {"error": "Assessment schedule unit already exists!"}
    NO_ASSESSMENT_SCHEDULE_UNIT = {"error": "Assessment schedule unit does not exist!"}

    ASSESSMENT_STATUS_EXISTS = {"error": "Assessment status already exists!"}
    NO_ASSESSMENT_STATUS = {"error": "Assessment status does not exist!"}
    
    NOTATION_EXISTS = {"error": "Notation already exists!"}
    NO_NOTATION = {"error": "Notation does not exist!"}
    
    ATTENDANCE_ID_REQUIRED = {"error": "Attendance id is required!"}

    # candidate schema
    CAN_NOT_SUBMIT_ANSWER = {
        "error": "Cannot submit answer.Provided data are invalid for the given fields!"
    }
    ASSESSMENT_NOT_READY_YET = {
        "error": "Assessment is not ready yet. Contact the paper coordinator!"
    }
    ASSESSMENT_NOT_PUBLISHED_YET = {
        "error": "Assessment is not published yet. Contact the paper coordinator!"
    }
    ALREADY_FINISHED_TEST = {
        "error": "You have already finished the test.Contact the paper coordinator!"
    }

    CAN_NOT_START_ASSESSMENT_YET = {"error": "You cannot start the assessment yet!"}
    EXCEEDED_ALLOCATED_EXAM_TIME = {
        "error": "Time's up! You have exceeded the allocated paper duration. Please contact the Administrator!"
    }
    EXCEEDED_TIME_BUFFER = {
        "error": "You have exceeded the time buffer to access the paper. Please contact admin!"
    }
    EXAM_NOT_STARTED_YET = {"error": "Paper has not started yet!"}
    
    ALREADY_REQUESTED_TO_GRADE = {"error": "Already requested to the selected teacher!"}
    

    NO_UPCOMING_CHILD_ASSESSMENTS = {"error": "No upcoming child assessments!"}
    NO_CANDIDATE = {"error": "Candidate is not found!"}
    NO_CANDIDATES = {"error": "No matched candidates found!"}
    FINALIZE_GRADE_ERROR = {
        "error": "Failed to finalize grades. Please make sure all the answers are graded!"
    }
    INVALID_PARAMETER_FOR_CANDIDATE_OR_ASSESSMENT = {
        "error": "Invalid candidate or assessment paramenters!"
    }

    # user_management schema
    STUDENT_USER_EXISTS_WITH_EMAIL = {"error": "student user exists with the email!"}
    STAFF_USER_EXISTS_WITH_EMAIL = {"error": "staff user exists with the email!"}

    # about_us schema
    ABOUT_US_ID_REQUIRED = {"error": "about_us id is required!"}
    NO_ABOUT_US = {"error": "About us not found!"}

    # chat schema
    INVALID_CHAT_PARAMETER_VALUE = {
        "error": "Invalid parameter value.Please provide a valid integer value for 'node id'!"
    }

    # announcement schema
    NO_ANNOUNCEMENT = {"error": "Announcement not found!"}
    ANNOUNCEMENT_ID_REQUIRED = {"error": "announcement_id is required!"}
    NO_NOTIFICATION = {"error": "Notification not found!"}

    # attendance schema
    ATTENDANCE_ENTRY_EXISTS = {"error": "Attendance has already been added!"}
    ATTENDANCE_DOES_NOT_EXIST = {"error": "Attendance does not exist"}
    INVALID_ATTENDANCE_PARAMETER = {
        "error": "Invalid parameter value. Please provide a valid integer value for 'node id'!"
    }

    # attribute schema
    ORGANIZATION_ID_REQUIRED = {"error": "organization_id is required!"}
    NO_ORGANIZATION = {"error": "Organization not found!"}

    # calendar schema
    YEAR_AND_MONTH_REQUIRED = {"error": "Year and month are required!"}
    START_DATE_REQUIRED = {"error": "event_start_date is required!"}
    EVENT_ID_REQUIRED = {"error": "entry_id is required!"}
    NO_CALENDAR_EVENT = {"error": "Calendar event not found!"}
    USER_ID_REQUIRED = {"error": "user_id is required!"}

    # enrollment schema
    STUDENT_ENROLLMENT_EXISTS = {"error": "Student has already been enrolled!"}
    TEACHER_ENROLLMENT_EXISTS = {"error": "Teacher has already been enrolled!"}
    ENROLLMENT_ID_REQUIRED = {"error": "enrollment_id is required!"}
    NO_STUDENT_ENROLLMENT = {"error": "Enrollment not found!"}
    NO_TEACHER_ENROLLMENT = {"error": "Enrollment not found!"}

    # feedback_schema
    NO_FEEDBACK = {"error": "Feedback not found!"}

    # h_tree schema
    NO_FORM_ATTACHMENT_LISTS = {"error": "form attachment lists not found!"}
    NO_LINK_FORM_ATTACHMENT_LISTS = {"error": "form link attachment lists not found!"}
    NO_DROPDOWN_FORM_LISTS = {"error": "Dropdown form lists not found!"}
    FORM_DISPLAY_TITLE_NOT_FOUND = {"error": "form display title not found!"}
    NODE_MIDS_WITH_FORM_DISPLAY_TITLES_NOT_FOUND = {
        "error": "node mids with form display title not found!"
    }
    THIS_FORM_LINK_ALREADY_EXISTS = {"error": "This form link alredy exists!"}
    THIS_IS_NOT_A_LINK_FORM = {"error": "This is not a link form!"}

    NO_HIERARCHY_NODES = {"error": "Hierarchy nodes not found!"}
    SITEMAP_NOT_FOUND = {"error": "Sitemap not found!"}
    ATTENDANCE_FORM_NOT_FOUND = {"error": "Attendance form not found!"}
    ENROLLMENT_FORM_NOT_FOUND = {"error": "Enrollment form not found!"}
    NO_HIERARCHY_LIST = {"error": "Hierarchy list not found!"}
    NO_HIERARCHY_FORMS = {"error": "Hierarchy forms not found!"}
    NO_REGISTRATION_INFO = {"error": "No registration information!"}
    NO_DASHBOARD_CONTENT = {"error": "No dashboard content!"}
    NO_ENROLLMENT_INFO = {"error": "No enrollment information!"}
    NO_CALENDAR_CONTENT = {"error": "No calendar content!"}
    NO_DASHBOARD_STATISTICS = {"error": "No dashboard statistics!"}
    NO_QUESTION_STATISTICS = {"error": "No question statistics!"}
    NO_REMINDERS = {"error": "No reminders!"}
    REMINDERS_UPDATE_FAILED = {"error": "Reminders update failed!"}
    MISSING_REQUIRED_FIELDS = {"error": "Missing required fields!"}
    FORM_TYPE_ALREADY_EXISTS = {"error": "Form type alredy exists!"}
    NO_FORM_TYPE = {"error": "No form type!"}
    TABLE_LOG_ALREADY_EXISTS = {"error": "Table log alredy exists!"}
    NO_TABLE_LOG = {"error": "No table log!"}
    FORM_LIST_ALREADY_EXISTS = {"error": "Form list alredy exists!"}
    NO_FORM_LIST = {"error": "No form list!"}
    TABLE_DISPLAY_FIELD_ALREADY_EXISTS = {"error": "Table display field alredy exists!"}
    NO_TABLE_DISPLAY_FIELD = {"error": "No table disply field!"}
    TABLE_MAP_ALREADY_EXISTS = {"error": "Table map alredy exists!"}
    NO_TABLE_MAP = {"error": "No table map!"}

    # lms schema
    NO_DOCUMENT = {"error": "Document not found!"}
    NO_TOPIC = {"error": "Topic not found!"}
    NO_TYPE = {"error": "Document type not found!"}
    NO_CONTENT ={"error": "Content not found!"}
    NO_DEADLINE = {"error": "Deadline not found!"}
    DOCUMENT_ID_REQUIRED = {"error": "document_id is required!"}
    DOCUMENT_TOPIC_ID_REQUIRED = {"error": "topic id is required!"}
    DOCUMENT_TYPRE_ID_REQUIRED = {"error": "document_type_id is required!"}
    CONTENT_ID_REQUIRED = {"error": "content_id is required!"}
    DEADLINE_ID_REQUIRED = {"error": "deadline_id is required!"}
    
    # video schema
    NO_VIDEO = {"error": "Video not found!"}
    NO_VIDEO_TOPIC = {"error": "Video topic not found!"}
    VIDEO_ID_REQUIRED = {"error": "video_id is required!"}
    VIDEO_TOPIC_ID_REQUIRED = {"error": "video topic id is required!"}
    
    # video proggress schema
    NO_VIDEO_PROGRESS = {"error": "Video progress not found!"}

    # mark sheet schema
    NO_STUDENT_MARKS = {"error": "Student marks not found!"}
    NO_MODULE_SUBJECT = {"error": "Module subject not found!"}
    SUBJECT_ALREADY_EXISTS = {"error": "Cannot add already added subject name!"}
    SUBJECT_CODE_ALREADY_EXISTS = {"error": "Cannot add already added subject code!"}

    NO_OVERALL_COMMENT = {"error": "No overall comment found!"}
    
    #evaluate_a
    ITEM_ALREADY_EXISTS = {"error": "Cannot add already added items!"}
    TITLE_ALREADY_EXISTS = {"error": "Cannot add already added titles!"}
    CHOICE_ALREADY_EXISTS = {"error": "Cannot add already added choices!"}

    # paper schema
    PAPER_ALREADY_EXISTS = {"error": "Cannot add already added paper!"}
    NODE_MID_REQUIRED = {"error": "node_mid is required!"}
    NO_MAPPED_PAPERS = {"error": "No mapped papers available!"}
    NO_PAPER = {"error": "Paper not found!"}
    NO_PAPER_IDS = {"error": "No paper_ids provided!"}
    NO_NODE_MID = {"error": "No node_mid provided!"}
    NO_REGISTERED_TEACHERS = {"error": "No registered teachers available!"}

    INVALID_ENROLLMENT = {"error": "Invalid enrollment!"}
    NO_ENROLLED_PAPERS = {"error": "No enrolled papers under node available!"}
    NO_ENROLLED_PAPERS_FOR_STUDENT = {
        "error": "No enrolled papers under node for student available!"
    }
    ENROLL_USER_ID_REQUIRED = {"error": "enroll_user_id is required!"}

    # payment schema
    AMOUNT_ID_REQUIRED = {"error": "id is required!"}
    NO_AMOUNT = {"error": "Amount not found!"}
    PAYMENT_DOC_NOT_FOUND = {"error": "Receipt detail not found!"}
    DISCOUNT_ALREADY_EXISTS = {"error": "Discount is already exists!"}
    NO_DISCOUNT = {"error": "Discount not Found!"}

    # progress_catchup schema
    PROGRESS_CATCHUP_ID_REQUIRED = {"error": "id is required!"}
    NO_PROGRESS_CATCHUP = {"error": "Progress catchup not found!"}

    # quiz schema
    ASSESSMENT_QUIZ_ALREADY_EXISTS = {
        "error": "Cannot add already added assessment quiz!"
    }
    NO_MAPPED_ASSESSMENT_QUIZZES = {"error": "No mapped assessment quizzes available!"}
    NO_ASSESSMENT_QUIZ_IDS = {"error": "No assessment quiz_ids provided!"}
    NO_NODE_MID = {"error": "No node_mid provided!"}

    # registration schema
    EMAIL_REQUIRED = {"error": "email is required!"}
    NO_ADMIN = {"error": "Admin not found!"}
    ADMIN_ID_REQUIRED = {"error": "Admin user_id is required!"}

    NO_TEACHER = {"error": "Teacher not found!"}
    TEACHER_ID_REQUIRED = {"error": "Teacher user_id is required!"}

    ROLE_ID_REQUIRED = {"error": "Role id is required!"}
    NO_ROLE = {"error": "Role not found!"}

    REGISTRATION_EMAIL_EXISTS = (
        "Your email address already exists in the system. Try with another mail!"
    )
    STUDENT_EMAIL_EXISTS = "Student email address already exists in progress!"

    NO_PARENT = {"error": "Parent not found!"}
    NO_PARENT_GROUP = {"error": "Parent group not found!"}
    PARENT_ID_REQUIRED = {"error": "Parent user_id is required!"}

    NO_STUDENT = {"error": "Student not found!"}
    NO_STUDENTS_EXIST = {"error": "No students exist for given ids!"}
    NO_STUDENTS = {"error": "No students for given parent!"}
    NO_STUDENT_CREATE_USER_DETAIL = {"error": "Student create user detail not found!"}
    STUDENT_REFERENCE_ID_NULL = {"error": "Student reference_id is null!"}
    STUDENT_ID_REQUIRED = {"error": "stu_id is required!"}

    NO_STUDENT_ADDRESS = {"error": "Student address not found!"}
    STUDENT_ADDRESS_ID_REQUIRED = {"error": "student_address_id is required!"}

    NO_REGISTRATION_LIMIT = {"error": "Registration limit not found!"}
    REGISTRATION_LIMIT_ID_REQUIRED = {"error": "Registration limit_id is required!"}

    INCORRECT_PASSWORD = {"error": "Incorrect password!"}
    NO_EMAIL = {"error": "Email not found!"}
    
    NO_CGC_UPLOAD = {"error": "Document not found!"}
    
    NO_UPLOAD = {"error": "Document not found!"}

    # settings schema
    NO_CITY = {"error": "City not found!"}
    CITY_ID_REQUIRED = {"error": "city_id is required!"}
    NO_CITIES_FOR_PROVINCE = {"error": "Cities not found for the province!"}

    NO_COUNTRY = {"error": "Country not found!"}
    COUNTRY_ID_REQUIRED = {"error": "country_id is required!"}

    NO_GENDER = {"error": "Gender not found!"}
    GENDER_ID_REQUIRED = {"error": "gender_id is required!"}
    CHECK_GENDER_IN_USE = {
        "error": "Gender currently in use.Please remove gender where it is in use!"
    }
    NO_IDTYPE = {"error": "Id Type not found!"}
    IDTYPE_ID_REQUIRED = {"error": "IdType_id is required!"}
    CHECK_IDTYPE_IN_USE = {
        "error": "Id Type currently in use.Please remove Id Type where it is in use!"
    }
    NO_DESIGNATION = {"error": "Designation not found!"}
    DESIGNATION_ID_REQUIRED = {"error": "designation_id is required!"}
    CHECK_DESIGNATION_IN_USE = {
        "error": "Designation currently in use.Please remove designation where it is in use!"
    }
    HIGHER_IN_USE = {
        "error": "Qualification currently in use.Please remove Qualification where it is in use!"
    }
    CHECK_EMP_IN_USE = {
        "error": "Employee type currently in use.Please remove Employee type where it is in use!"
    }
    NO_EDUCATION = {"error": "Higher education not found!"}
    EDUCATION_ID_REQUIRED = {"error": "id is required!"}
    CHECK_EDUCATION_IN_USE = {
        "error": "Higher education currently in use.Please remove Higher education where it is in use!"
    }
    
    NO_MODE = {"error": "mode not found!"}
    MODE_ID_REQUIRED = {"error": "id is required!"}
    CHECK_MODE_IN_USE = {
        "error": "mode of employment currently in use.Please remove mode of employment where it is in use!"
    }

    GRADE_ALREADY_EXISTS = {"error": "Grade already exists!"}
    SHORT_CODE_ALREADY_EXISTS =  {"error": "Grade short code already exists!"}
    NO_GRADE = {"error": "Grade not found!"}
    NO_LIMIT = "Grade not found in registration limit!"
    GRADE_ID_REQUIRED = {"error": "grade_id is required!"}
    
    EMPLOYMENT_ALREADY_EXISTS = {"error": "employment already exists!"}
    EMPLOYMENT_ID_REQUIRED = {"error": "emp_id is required!"}
    NO_EMPLOYMENT = {"error": "Employment not found!"}

    GRADE_SCALE_ALREADY_EXISTS = {"error": "Grade scale already exists!"}
    NO_GRADE_SCALE = {"error": "Grade scale not found!"}
    SCALE_ID_REQUIRED = {"error": "scale_id is required!"}

    AUTHOR_ALREADY_EXISTS = {"error": "Author already exists!"}
    NO_AUTHOR = {"error": "Author not found!"}
    AUTHOR_ID_REQUIRED = {"error": "author_id is required!"}

    AUTHOR_TYPE_ALREADY_EXISTS = {"error": "Author type already exists!"}
    NO_AUTHOR_TYPE = {"error": "Author type not found!"}
    AUTHOR_TYPE_ID_REQUIRED = {"error": "author_type_id is required!"}

    CHAPTER_ALREADY_EXISTS = {"error": "Chapter already exists!"}
    NO_CHAPTER = {"error": "Chapter not found!"}
    CHAPTER_ID_REQUIRED = {"error": "chapter_id is required!"}

    SOURCE_ALREADY_EXISTS = {"error": "Source already exists!"}
    NO_SOURCE = {"error": "Source not found!"}
    SOURCE_ID_REQUIRED = {"error": "source_id is required!"}

    SUBJECT_ALREADY_EXISTS = {"error": "Subject already exists!"}
    NO_SUBJECT = {"error": "Subject not found!"}
    SUBJECT_ID_REQUIRED = {"error": "subject_id is required!"}

    DIFFICULTY_ALREADY_EXISTS = {"error": "Difficulty already exists!"}
    
    STATUS_ALREADY_EXISTS = {"error": "Status already exists!"}
    NO_DIFFICULTY = {"error": "Difficulty not found!"}
    DIFFICULTY_ID_REQUIRED = {"error": "difficulty_id is required!"}

    LANGUAGE_ALREADY_EXISTS = {"error": "Language already exists!"}
    NO_LANGUAGE = {"error": "Language not found!"}
    LANGUAGE_ID_REQUIRED = {"error": "language_id is required!"}

    PRIVILEGE_ALREADY_EXISTS = {"error": "Privilege already exists!"}
    NO_PRIVILEGE = {"error": "Privilege not found!"}
    PRIVILEGE_ID_REQUIRED = {"error": "privilege_id is required!"}

    TERM_ALREADY_EXISTS = {"error": "Term already exists!"}
    NO_TERM = {"error": "Term not found!"}
    TERM_ID_REQUIRED = {"error": "term_id is required!"}

    YEAR_ALREADY_EXISTS = {"error": "Year already exists!"}
    NO_YEAR = {"error": "Year not found!"}
    YEAR_ID_REQUIRED = {"error": "year_id is required!"}
    
    REPORT_TITLE_ALREADY_EXISTS = {"error": "Title already exists!"}
    NO_REPORT_TITLE = {"error": "Title not found!"}
    REPORT_TITLE_ID_REQUIRED = {"error": "Title_id is required!"}
    REPORT_TITLE_ALREDY_REFFERANCED_UPDATE = {
        "error": "Unable to update, This Title is already being marked"
    }
    REPORT_TITLE_ALREADY_REFERENCED_DELETE = {
        "error": "Unable to delete, This Title is already being marked"
    }

    REPORT_SUBJECT_ALREADY_EXISTS = {"error": "This subject name already exists!"}
    NO_REPORT_SUBJECT = {"error": "Subject not found!"}
    NO_REPORT_COMMENT = {"error": "Comment not found!"}
    REPORT_SUBJECT_ID_REQUIRED = {"error": "Subject_id is required!"}
    REPORT_SUBJECT_ALREDY_REFFERANCED_UPDATE = {
        "error": "Unable to update, This Subject is already being marked"
    }
    REPORT_SUBJECT_ALREADY_REFERENCED_DELETE = {
        "error": "Unable to delete, This Subject is already being marked"
    }

    REPORT_ITEM_ID_REQUIRED = {"error": "item_id is required!"}
    FORM_SETUP_ID_REQUIRED = {"error": "form_id is required!"}
    NO_ITEM = {"error": "Item not found!"}
    
    REPORT_ITEM_ALREDY_REFFERANCED_UPDATE = {
        "error": "Unable to update, This Item is already being marked"
    }

    TEACHER_COMMENT_ID_REQUIRED = {"error": "comment_id is required!"}

    NODE_GROUP_ALREADY_EXISTS = {"error": "Node group already exists!"}
    NO_NODE_GROUP = {"error": "Node group not found!"}
    NODE_GROUP_ID_REQUIRED = {"error": "Node group_id is required!"}
    CHECK_NODE_GROUP_IN_USE = {
        "error": "Node group currently in use.Please remove node group title where it is in use!"
    }

    NO_PROVINCE = {"error": "Province not found!"}
    NO_PROVINCES_FOR_COUNTRY = {"error": "Provinces not found for the country!"}
    PROVINCE_ID_REQUIRED = {"error": "province_id is required!"}

    NO_STATUS = {"error": "Status not found!"}
    STATUS_ID_REQUIRED = {"error": "status_id is required!"}
    NO_STATUSES_FOR_STATUS_TYPE = {"error": "Statuses not found for the status type!"}

    NO_STATUS_TYPE = {"error": "Status type not found!"}
    STATUS_TYPE_ID_REQUIRED = {"error": "Status type type_id is required!"}
    STATUS_TYPE_NAME_REQUIRED = {"error": "Status type name is required!"}

    NO_STUDENT_ADDRESS_TYPE = {"error": "Student address type not found!"}
    STUDENT_ADDRESS_TYPE_ID_REQUIRED = {"error": "student_address_type_id is required!"}

    NO_TITLE = {"error": "Title not found!"}
    TITLE_ID_REQUIRED = {"error": "title_id is required!"}
    CHECK_TITLE_IN_USE = {
        "error": "Title currently in use.Please remove title where it is in use!"
    }

    NO_CAL_EVENT_TYPE = {"error": "Calendar event type not found!"}
    CAL_EVENT_TYPE_ID_REQUIRED = {"error": "cal_event_type_id is required!"}
    CHECK_CAL_EVENT_TYPE_IN_USE = {
        "error": "Calendar event type currently in use.Please remove calendar event type where it is in use!"
    }

    NO_PAYMENT_METHOD = {"error": "Payment method not found!"}
    PAYMENT_METHOD_ID_REQUIRED = {"error": "payment_method_id is required!"}
    CHECK_PAYMENT_METHOD_IN_USE = {
        "error": "Payment method currently in use. Please remove payment method where it is in use!"
    }

    NO_ANNOUNCEMENT_TOPIC = {"error": "Announcement topic not found!"}
    ANNOUNCEMENT_TOPIC_ID_REQUIRED = {"error": "announcement_topic_id is required!"}
    CHECK_ANNOUNCEMENT_TOPIC_IN_USE = {
        "error": "announcement_topic currently in use. Please remove announcement topic where it is in use!"
    }

    NO_REQUEST_EXPIRATION_ENTRY = {"error": "Request expiration entry not found!"}
    EXPIRATION_ID_REQUIRED = {"error": "expiration_id is required!"}

    NODE_GROUP_HIERARCHY_ALREADY_EXISTS = {"error": "Node group hierarchy already exists!"}
    NO_NODE_GROUP_HIERARCHY = {"error": "Node group hierarchy not found!"}
    NODE_GROUP_HIERARCHY_ID_REQUIRED = {"error": "node_group_hierarchy_id is required!"}

    # subscription schema
    LEVEL_GRADE_MAPPING_EXISTS = {"error": "This Level Grade mapping already exists!"}
    LEVEL_GRADE_ID_REQUIRED = {"error": "level_grade_id is required!"}
    NO_LEVEL_GRADE = {"error": "Level grade not found!"}
    CAN_NOT_DELETE_LEVEL_GRADE = {
        "error": "Cannot delete level grade.Level grade already in use"
    }

    LEVEL_PRICE_ID_REQUIRED = {"error": "level_price_id is required!"}
    NO_LEVEL_PRICE = {"error": "Level price not found!"}
    CAN_NOT_DELETE_LEVEL_PRICE = {
        "error": "Cannot delete level grade.Level price already in use"
    }

    CREDIT_PACKAGE_PRICE_ID_REQUIRED = {"error": "credit_package_price_id is required!"}
    NO_CREDIT_PACKAGE_PRICE = {"error": "Credit package price not found!"}
    CAN_NOT_DELETE_CREDIT_PACKAGE_PRICE = {
        "error": "Cannot delete, credit package price already in use"
    }

    LEVEL_ID_REQUIRED = {"error": "level_id is required!"}
    NO_LEVEL = {"error": "Level not found!"}
    CAN_NOT_DELETE_LEVEL = {"error": "Cannot delete level.Level already in use"}

    TYPE_ID_REQUIRED = {"error": "type_id is required!"}
    NO_TYPE = {"error": "Type not found!"}
    CAN_NOT_DELETE_TYPE = {"error": "Cannot delete type.Type already in use"}

    CREDIT_PACKAGE_ID_REQUIRED = {"error": "Credit package id is required!"}
    NO_PACKAGE = {"error": "Package not found!"}
    CAN_NOT_DELETE_CREDIT_PACKAGE = {"error": "Cannot delete credit package. Credit package already in use"}

    NO_AVAILABLE_PURCHASED_CREDITS = {"error": "No available purchased credits!"}

    CREDIT_CATEGORY_EXISTS = {"error": "Credit category already exists!"}
    CREDIT_CATEGORY_NOT_FOUND = {"error": "Credit category not found!"}
    CURRENCY_TYPE_EXISTS = {"error": "Currency type already exists!"}
    CURRENCY_TYPE_ALREADY_EXISTS = "Currency type already exists!"
    CURRENCY_TYPE_NOT_FOUND = {"error": "Currency type not found!"}
    CREDIT_PRICE_EXISTS = {"error": "One credit price for currency type already exists!"}
    CREDIT_PRICE_NOT_FOUND = {"error": "One credit price not found!"}
    PURCHASE_METHOD_EXISTS = "Purchase method already exists!"
    NO_PURCHASE_METHOD = {"error": "Purchase method not found!"}
    NO_CREDIT_CATEGORY_STATUS = {"error": "Credit category status does not exist!"}
    CREDIT_CATEGORY_STATUS_EXISTS = {"error": "Credit category status already exists!"}

    BLOCK_NOT_FOUND = {"error": "Block Not Found!"}
    NO_REMINDERS = {"error": "No reminders!"}
    REMINDERS_UPDATE_FAILED = {"error": "Reminders update failed!"}
    BLOCK_HAS_REFFERANCE = {"error": "Block has references and cannot be deleted!"}
    MISSING_REQUIRED_FIELDS = {"error": "Missing required fields!"}

    NO_APP_CONFIG = {"error": "App config does not exist!"}
    APP_CONFIG_EXISTS = {"error": "App config already exists!"}
    
    #config schema
    TENANT_ALREADY_EXISTS = {"error": "Tenant already exists!"}
    NO_TENANT = {"error": "Tenant not found!"}
    TENANT_ID_REQUIRED = {"error": "tenant_id is required!"}

    GLOBAL_PARAMETER_ALREADY_EXISTS = {"error": "Global parameter already exists!"}
    NO_GLOBAL_PARAMETER = {"error": "Global paramter not found!"}
    GLOBAL_PARAMETER_ID_REQUIRED = {"error": "parameter_id is required!"}

    TENANT_PARAMETER_ALREADY_EXISTS = {"error": "Tenant parameter already exists!"}
    NO_TENANT_PARAMETER = {"error": "Tenant parameter not found!"}
    TENANT_PARAMETER_ID_REQUIRED = {"error": "tenant_parameter_id is required!"}

    TENANT_LOGO_ALREADY_EXISTS = {"error": "Tenant logo already exists!"}
    NO_TENANT_LOGO = {"error": "Tenant logo not found!"}
    TENANT_LOGO_ID_REQUIRED = {"error": "logo_id is required!"}

    #academic schema
    INSTITUTION_EXISTS = {"error": "Institution already exists!"}
    NO_INSTITUTION = {"error": "Institution not found!"}

    FACULTY_EXISTS = {"error": "Faculty already exists!"}
    NO_FACULTY = {"error": "Faculty not found!"}

    DEPARTMENT_EXISTS = {"error": "Department already exists!"}
    NO_DEPARTMENT = {"error": "Department not found!"}

    PROGRAM_TYPE_EXISTS = {"error": "Program type already exists!"}
    NO_PROGRAM_TYPE = {"error": "Program type not found!"}

    LEVEL_TYPE_EXISTS = {"error": "Level type already exists!"}
    NO_LEVEL_TYPE = {"error": "Level type not found!"}

    LEVEL_EXISTS = {"error": "Level already exists!"}
    NO_LEVEL = {"error": "Level not found!"}

    PROGRAM_EXISTS = {"error": "Program already exists!"}
    NO_PROGRAM = {"error": "Program not found!"}

    COURSE_EXISTS = {"error": "Course already exists!"}
    NO_COURSE = {"error": "Course not found!"}

    BATCH_EXISTS = {"error": "Batch already exists!"}
    NO_BATCH = {"error": "Batch not found!"}

    SEMESTER_EXISTS = {"error": "Semester already exists!"}
    NO_SEMESTER = {"error": "Semester not found!"}

    MODULE_EXISTS = {"error": "Module already exists!"}
    NO_MODULE = {"error": "Module not found!"}

    LESSON_EXISTS = {"error": "Lesson already exists!"}
    NO_LESSON = {"error": "Lesson not found!"}

    PROGRAM_COURSE_EXISTS = {"error": "Program course already exists!"}
    NO_PROGRAM_COURSE = {"error": "Program course not found!"}

    COURSE_MODULE_EXISTS = {"error": "Course module already exists!"}
    NO_COURSE_MODULE = {"error": "Course module not found!"}

    OFFERED_COURSE_EXISTS = {"error": "Offered course already exists!"}
    NO_OFFERED_COURSE = {"error": "Offered course not found!"}

    OFFERED_PROGRAM_EXISTS = {"error": "Offered program already exists!"}
    NO_OFFERED_PROGRAM = {"error": "Offered program not found!"}
    NO_OPEN_OFFERED_PROGRAM = {"error": "No offered programs currently open for registration!"}
    REGISTERED_OFFERED_PROGRAM_EXISTS = {"error": "You have already registered for this offered program!"}

    REQUIREMENT_TYPE_EXISTS = {"error": "Requirement type already exists!"}
    NO_REQUIREMENT_TYPE = {"error": "Requirement type not found!"}
    NO_OPEN_OFFERED_COURSE = {"error": "No offered courses currently open for enrollment!"}
    ENROLLED_OFFERED_COURSE_EXISTS = {"error": "You are already enrolled in this offered course!"}

    REQUIREMENT_EXISTS = {"error": "Requirement already exists!"}
    NO_REQUIREMENT = {"error": "Requirement not found!"}
    NO_PENDING_STATUS = {"error": "Pending status not configured in settings!"}

    NO_PROGRAM_REGISTRATION = {"error": "Program registration not found!"}
    NO_COURSE_ENROLLMENT = {"error": "Course enrollment not found!"}
    INVALID_REGISTER_ENROLL_ACTION = {"error": "Invalid action! Must be 'approve', 'reject', 'withdraw' or ''waitinglist'!"}

    PRICE_CONFIG_EXISTS = {"error": "Fee Configuration already exist for the selected group!"}
    NO_PRICE_CONFIG = {"error": "Price config not found!"}

    INSTALLMENT_TYPE_EXISTS = {"error": "Installment type already exists!"}
    NO_INSTALLMENT_TYPE = {"error": "Installment type not found!"}

    FEE_TYPE_EXISTS = {"error": "Fee type already exists!"}
    NO_FEE_TYPE = {"error": "Fee type not found!"}

    PAYMENT_PLAN_EXISTS = {"error": "Payment plan already exists!"}
    NO_PAYMENT_PLAN = {"error": "Payment plan not found!"}

    PRICE_EXISTS = {"error": "Price already exists!"}
    NO_PRICE = {"error": "Price not found!"}

    PAYMENT_PLAN_PRICE_EXISTS = {"error": "Payment plan price already exists!"}
    NO_PAYMENT_PLAN_PRICE = {"error": "Payment plan price not found!"}

    PAYMENT_PRICE_PLAN_EXISTS = {"error": "Payment price plan already exists!"}
    NO_PAYMENT_PRICE_PLAN = {"error": "Payment price plan not found!"}

    # status codes
    STATUS_CODE_400 = 400
    STATUS_CODE_401 = 401
    STATUS_CODE_403 = 403
    STATUS_CODE_404 = 404
    STATUS_CODE_500 = 500
    STATUS_CODE_405 = 405


class Success:
    # question schema
    AZURE_QUESTION_STORAGE_SAS_TOKEN_RETRIEVE_SUCCESS = {
        "success": "Azure question storage SAS token retrieved successfully!!"
    }
    QUESTION_CREATE_SUCCESS = {"success": "Question created successfully!"}
    ALL_QUESTIONS_RETRIEVE_SUCCESS = {
        "success": "All questions retrieved successfully!"
    }
    QUESTION_RETRIEVE_SUCCESS = {"success": "Question retrieved successfully!"}
    ALL_QUESTIONS_TOTAL_COUNT_RETRIEVE_SUCCESS = {
        "success": "All questions total count retrieved successfully!"
    }
    ALL_CREATED_QUESTIONS_BY_USER_RETRIEVE_SUCCESS = {
        "success": "All created questions by user retrieved successfully!"
    }
    ALL_FILTERED_QUESTION_STATISTICS_RETRIEVE_SUCCESS = {
        "success": "All filtered question statistics retrieved successfully!"
    }
    ALL_FILTERED_CREATED_QUESTIONS_BY_USER_RETRIEVE_SUCCESS = {
        "success": "All filtered created questions by user retrieved successfully!"
    }
    ALL_FILTERED_PUBLIC_QUESTIONS_RETRIEVE_SUCCESS = {
        "success": "All filtered public questions retrieved successfully!"
    }
    ALL_FILTERED_LIBRARY_QUESTIONS_RETRIEVE_SUCCESS = {
        "success": "All filtered library questions retrieved successfully!"
    }
    ALL_FILTERED_SHARED_QUESTIONS_RETRIEVE_SUCCESS = {
        "success": "All filtered shared questions retrieved successfully!"
    }
    ALL_SHARED_QUESTIONS_RETRIEVE_SUCCESS = {
        "success": "All shared questions retrieved successfully!"
    }
    ALL_CREATED_AND_SHARED_QUESTIONS_RETRIEVE_SUCCESS = {
        "success": "All created and shared questions retrieved successfully!"
    }
    ALL_FILTERED_CREATED_AND_SHARED_QUESTIONS_RETRIEVE_SUCCESS = {
        "success": "All filtered created and shared questions retrieved successfully!"
    }
    ALL_CREATED_QUESTIONS_FOR_GIVEN_IDS_FOR_CHIEF_ASSESSOR_RETRIEVE_SUCCESS = {
        "success": "All created questions for given IDs for Cheif Assessor retrieved successfully!"
    }
    ALL_CREATED_QUESTIONS_FOR_GIVEN_IDS_FOR_ASSESSORS_AND_CANDIDATES_RETRIEVE_SUCCESS = {
        "success": "All created questions for given IDs for Assessors and Candidates retrieved successfully!",
    }
    QUESTION_UPDATE_SUCCESS = {"success": "Question updated successfully!"}
    QUESTION_BULK_UPDATE_SUCCESS = {"success": "Questions updated as a bulk successfully!"}
    QUESTION_DELETE_SUCCESS = {"success": "Question deleted successfully"}
    ALL_NEEDED_COUNT_VALUES_FOR_TEACHER_DASHBOARD_RETRIEVE_SUCCESS = {
        "success": "All needed count values for teacher dashboard retrieved successfully!"
    }

    QUESTION_SHARE_CREATE_SUCCESS = {"success": "Question share created successfully!"}
    SHARED_USERS_FOR_QUESTION_RETRIEVE_SUCCESS = {
        "success": "Shared users for a question retrieved successfully!"
    }
    UNSHARE_QUESTION_SUCCESS = {"success": "Unshared the question"}
    ALL_SHARED_QUESTIONS_BY_SHARED_WITH_USER_ID_RETRIEVE_SUCCESS = {
        "success": "All shared questions by the shared with user id retrieved successfully!"
    }
    QUESTION_SHARE_DELETE_SUCCESS = {"success": "Question share deleted successfully!"}

    # question meta data
    QUESTION_CATEGORY_CREATE_SUCCESS = {
        "success": "Question category created successfully!"
    }
    QUESTION_CATEGORY_RETRIEVE_SUCCESS = {
        "success": "Question categories retrieved successfully!"
    }
    QUESTION_CATEGORY_UPDATE_SUCCESS = {
        "success": "Question category updated successfully!"
    }
    QUESTION_CATEGORY_DELETE_SUCCESS = {
        "success": "Question category deleted successfully!"
    }

    QUESTION_SOURCE_CREATE_SUCCESS = {
        "success": "Question source created successfully!"
    }
    QUESTION_SOURCE_RETRIEVE_SUCCESS = {
        "success": "Question sources retrieved successfully!"
    }
    QUESTION_SOURCE_UPDATE_SUCCESS = {
        "success": "Question source updated successfully!"
    }
    QUESTION_SOURCE_DELETE_SUCCESS = {
        "success": "Question source deleted successfully!"
    }

    QUESTION_TYPE_CREATE_SUCCESS = {"success": "Question type created successfully!"}
    QUESTION_TYPE_RETRIEVE_SUCCESS = {
        "success": "Question types retrieved successfully!"
    }
    QUESTION_TYPE_UPDATE_SUCCESS = {"success": "Question type updated successfully!"}
    QUESTION_TYPE_DELETE_SUCCESS = {"success": "Question type deleted successfully!"}

    QUESTION_ANSWER_TYPE_CREATE_SUCCESS = {"success": "Question answer type created successfully!"}
    QUESTION_ANSWER_TYPE_RETRIEVE_SUCCESS = {
        "success": "Question answer types retrieved successfully!"
    }
    QUESTION_ANSWER_TYPE_UPDATE_SUCCESS = {"success": "Question answer type updated successfully!"}
    QUESTION_ANSWER_TYPE_DELETE_SUCCESS = {"success": "Question answer type deleted successfully!"}

    QUESTION_PASSAGE_TYPE_CREATE_SUCCESS = {"success": "Question passage type created successfully!"}
    QUESTION_PASSAGE_TYPE_RETRIEVE_SUCCESS = {
        "success": "Question passage types retrieved successfully!"
    }
    QUESTION_PASSAGE_TYPE_UPDATE_SUCCESS = {"success": "Question passage type updated successfully!"}
    QUESTION_PASSAGE_TYPE_DELETE_SUCCESS = {"success": "Question passage type deleted successfully!"}

    QUESTION_PASSAGE_CREATE_SUCCESS = {"success": "Question passage created successfully!"}
    QUESTION_PASSAGE_RETRIEVE_SUCCESS = {
        "success": "Question passages retrieved successfully!"
    }
    QUESTION_PASSAGE_UPDATE_SUCCESS = {"success": "Question passage updated successfully!"}
    QUESTION_PASSAGE_DELETE_SUCCESS = {"success": "Question passage deleted successfully!"}

    # assessment meta data
    ASSESSMENT_CATEGORY_CREATE_SUCCESS = {
        "success": "Assessment category created successfully!"
    }
    ASSESSMENT_CATEGORY_RETRIEVE_SUCCESS = {
        "success": "Assessment categories retrieved successfully!"
    }
    ASSESSMENT_CATEGORY_UPDATE_SUCCESS = {
        "success": "Assessment category updated successfully!"
    }
    ASSESSMENT_CATEGORY_DELETE_SUCCESS = {
        "success": "Assessment category deleted successfully!"
    }

    EXAM_CATEGORY_CREATE_SUCCESS = {
        "success": "Exam category created successfully!"
    }
    EXAM_CATEGORY_RETRIEVE_SUCCESS = {
        "success": "Exam categories retrieved successfully!"
    }
    EXAM_CATEGORY_UPDATE_SUCCESS = {
        "success": "Exam category updated successfully!"
    }
    EXAM_CATEGORY_DELETE_SUCCESS = {
        "success": "Exam category deleted successfully!"
    }

    ASSESSMENT_ATTEMPT_CREATE_SUCCESS = {
        "success": "Assessment attempt created successfully!"
    }
    ASSESSMENT_ATTEMPT_RETRIEVE_SUCCESS = {
        "success": "Assessment attempts retrieved successfully!"
    }
    ASSESSMENT_ATTEMPT_UPDATE_SUCCESS = {
        "success": "Assessment attempt updated successfully!"
    }
    ASSESSMENT_ATTEMPT_DELETE_SUCCESS = {
        "success": "Assessment attempt deleted successfully!"
    }

    ASSESSMENT_SCHEDULE_UNIT_CREATE_SUCCESS = {
        "success": "Assessment schedule unit created successfully!"
    }
    ASSESSMENT_SCHEDULE_UNIT_RETRIEVE_SUCCESS = {
        "success": "Assessment schedule units retrieved successfully!"
    }
    ASSESSMENT_SCHEDULE_UNIT_UPDATE_SUCCESS = {
        "success": "Assessment schedule unit updated successfully!"
    }
    ASSESSMENT_SCHEDULE_UNIT_DELETE_SUCCESS = {
        "success": "Assessment schedule unit deleted successfully!"
    }

    ASSESSMENT_STATUS_CREATE_SUCCESS = {
        "success": "Assessment status created successfully!"
    }
    ASSESSMENT_STATUS_RETRIEVE_SUCCESS = {
        "success": "Assessment statuses retrieved successfully!"
    }
    ASSESSMENT_STATUS_UPDATE_SUCCESS = {
        "success": "Assessment status updated successfully!"
    }
    ASSESSMENT_STATUS_DELETE_SUCCESS = {
        "success": "Assessment status deleted successfully!"
    }

    NOTATION_CREATE_SUCCESS = {
        "success": "Notation created successfully!"
    }
    NOTATION_RETRIEVE_SUCCESS = {
        "success": "Notations retrieved successfully!"
    }
    NOTATION_UPDATE_SUCCESS = {
        "success": "Notation updated successfully!"
    }
    NOTATION_DELETE_SUCCESS = {
        "success": "Notation deleted successfully!"
    }

    ASSESSMENT_CHIEF_ASSESSOR_RETRIEVE_SUCCESS = {
        "success": "Assessment chief assessor retrieved successfully!"
    }
    ASSESSMENT_ASSESSOR_RETRIEVE_SUCCESS = {
        "success": "Assessment assessor retrieved successfully!"
    }
    ALL_ASSESSORS_RETRIEVE_SUCCESS = {
        "success": "All assessment assessors retrieved successfully!"
    }
    ASSESSORS_EDIT_SUCCESS = {"success": "Assessors edited successfully!"}
    ASSESSMENT_ASSESSOR_DATA_UPDATE_SUCCESS = {
        "success": "Assessment assessor data updated successfully!"
    }
    ASSESSOR_ADD_SUCCESS = {"success": "Assessor saved successfully!"}
    CHIEF_ASSESSOR_ADD_SUCCESS = {"success": "Chief Assessor saved successfully!"}

    ASSESSMENT_AUTOSHUFFLE_CREATE_UPDATE_SUCCESS = {
        "success": "Assessment autoshuffle created/updated successfully!"
    }
    ASSESSMENT_AUTOSHUFFLE_RETRIEVE_SUCCESS = {
        "success": "Assessment autoshuffle data retrieved successfully!"
    }

    ASSESSMENT_PROGRAM_CREATE_SUCCESS = {
        "success": "Assessment program created successfully!"
    }
    ASSESSMENT_PROGRAM_RETRIEVE_SUCCESS = {
        "success": "Assessment program data retrieved successfully!"
    }
    ALL_ASSESSMENT_PROGRAMS_RETRIEVE_SUCCESS = {
        "success": "All assessment programs retrieved successfully!"
    }
    ALL_ADMIN_ASSESSMENT_PROGRAMS_RETRIEVE_SUCCESS = {
        "success": "All admin assessment programs retrieved successfully!"
    }
    ALL_MY_ASSESSMENT_PROGRAMS_RETRIEVE_SUCCESS = {
        "success": "All my assessment programs retrieved successfully!"
    }
    ASSESSMENT_PROGRAM_BY_STATE_RETRIEVE_SUCCESS = {
        "success": "Assessment program by state retrieved successfully!"
    }
    ASSESSMENT_PROGRAM_UPDATE_SUCCESS = {
        "success": "Assessment program updated successfully!"
    }
    ASSESSMENT_PROGRAM_DELETE_SUCCESS = {
        "success": "Assessment program deleted successfully!"
    }

    ASSESSMENT_QUESTION_ADD_SUCCESS = {
        "success": "Question/s added to assessment successfully!"
    }
    ASSESSMENT_QUESTIONS_RETRIEVE_SUCCESS = {
        "success": "Assessment questions retrieved successfully!"
    }
    ASSESSMENT_SET_QUESTION_RETRIEVE_SUCCESS = {
        "success": "Set question of assessment retrieved successfully!"
    }
    ASSESSMENT_QUESTIONS_UPDATE_SUCCESS = {
        "success": "Assessment question/s updated successfully!"
    }
    ASSESSMENT_QUESTIONS_DELETE_SUCCESS = {
        "success": "Selected questions are removed successfully!"
    }
    ASSESSMENT_QUESTIONS_MARKS_OR_POSITION_UPDATE_SUCCESS = {
        "success": "Assessment Question/s Marks/Position updated successfully!"
    }

    ASSESSMENT_SCHEDULE_CREATE_SUCCESS = {
        "success": "Assessment schedule created successfully!"
    }
    ALL_ASSESSMENT_SCHEDULES_RETRIEVE_SUCCESS = {
        "success": "All assessment schedules data retrieved successfully!"
    }
    ASSESSMENT_SCHEDULE_RETRIEVE_SUCCESS = {
        "success": "Assessment schedule retrieved successfully!"
    }
    ASSESSMENT_SCHEDULE_UPDATE_SUCCESS = {
        "success": "Assessment schedule updated successfully!"
    }
    ASSESSMENT_SCHEDULE_DELETE_SUCCESS = {
        "success": "Assessment schedule removed successfully!"
    }

    ASSESSMENT_TERMS_CONDITIONS_RETRIEVE_SUCCESS = {
        "success": "All assessment terms and conditions retrieved successfully!"
    }
    ASSESSMENT_TERMS_CONDITIONS_FOR_LANGUAGE_RETRIEVE_SUCCESS = {
        "success": "Assessment terms and conditions for the language retrieved successfully!"
    }
    ASSESSMENT_TERMS_CONDITIONS_FOR_LANGUAGE_CREATE_SUCCESS = {
        "success": "Assessment terms and conditions for the language created successfully!"
    }
    ASSESSMENT_TERMS_CONDITIONS_FOR_LANGUAGE_UPDATE_SUCCESS = {
        "success": "Assessment terms and conditions for the language updated successfully!"
    }

    ASSESSMENT_CREATE_SUCCESS = {"success": "Assessment created successfully!"}
    ASSESSMENT_RETRIEVE_SUCCESS = {"success": "Assessment retrieved successfully!"}
    ASSESSMENT_VIEW_DETAILS_RETRIEVE_SUCCESS = {
        "success": "Assessment view details retrieved successfully!"
    }
    ALL_ASSESSMENTS_RETRIEVE_SUCCESS = {
        "success": "All assessments retrieved successfully!"
    }
    ALL_ASSESSMENTS_BY_STATE_RETRIEVE_SUCCESS = {
        "success": "All assessments by state retrieved successfully!"
    }
    ALL_ASSESSMENT_ANNOUNCEMENTS_RETRIEVE_SUCCESS = {
        "success": "All assessment announcements retrieved successfully!"
    }
    ALL_LATEST_CREATED_ASSESSMENTS_RETRIEVE_SUCCESS = {
        "success": "All latest created assessments retrieved successfully!"
    }
    ALL_PROCTORED_ASSESSMENTS_RETRIEVE_SUCCESS = {
        "success": "All proctored assessments retrieved successfully!"
    }
    ALL_NON_PROCTORED_ASSESSMENTS_RETRIEVE_SUCCESS = {
        "success": "All non proctored assessments retrieved successfully!"
    }
    ALL_CREATED_BY_ASSESSMENTS_RETRIEVE_SUCCESS = {
        "success": "All created by assessments retrieved successfully!"
    }
    ALL_MY_ASSESSMENTS_RETRIEVE_SUCCESS = {
        "success": "All my assessments retrieved successfully!"
    }
    ALL_ASSESSMENT_PROGRAM_ASSESSMENTS_RETRIEVE_SUCCESS = {
        "success": "All assessment program assessments retrieved successfully!"
    }
    ALL_ADMIN_ASSESSMENTS_RETRIEVE_SUCCESS = {
        "success": "All admin assessments retrieved successfully!"
    }
    ALL_ASSESSOR_ASSESSMENTS_RETRIEVE_SUCCESS = {
        "success": "All assessor assessments retrieved successfully!"
    }
    ALL_PUBLIC_ASSESSMENTS_RETRIEVE_SUCCESS = {
        "success": "All public assessments retrieved successfully!"
    }
    ALL_FILTERED_ASSESSMENTS_RETRIEVE_SUCCESS = {
        "success": "All filtered assessments retrieved successfully!"
    }
    ALL_FILTERED_MY_ASSESSMENTS_RETRIEVE_SUCCESS = {
        "success": "All filtered my assessments retrieved successfully!"
    }
    ALL_FILTERED_SHARED_ASSESSMENTS_RETRIEVE_SUCCESS = {
        "success": "All filtered shared assessments retrieved successfully!"
    }
    ALL_FILTERED_PUBLIC_ASSESSMENTS_RETRIEVE_SUCCESS = {
        "success": "All filtered public assessments retrieved successfully!"
    }
    ALL_FILTERED_READY_ASSESSMENTS_RETRIEVE_SUCCESS = {
        "success": "All filtered ready assessments retrieved successfully!"
    }
    ALL_ASSESSMENTS_TOTAl_COUNT_RETRIEVE_SUCCESS = {
        "success": "All assessments total count retrieved successfully!"
    }
    ALL_SHARED_ASSESSMENTS_TOTAL_COUNT_RETRIEVE_SUCCESS = {
        "success": "All shared assessments total count retrieved successfully!"
    }
    ALL_PUBLIC_ASSESSMENTS_TOTAL_COUNT_RETRIEVE_SUCCESS = {
        "success": "All public assessments total count retrieved successfully!"
    }
    ASSESSMENT_MAKE_EDITABLE_SUCCESS = {"success": "Assessment is made editable successfully!"}
    ASSESSMENT_FINALIZE_SUCCESS = {"success": "Assessment is finalized successfully!"}
    ASSESSMENT_UPDATE_SUCCESS = {"success": "Assessment updated successfully!"}
    ASSESSMENT_BULK_UPDATE_SUCCESS = {"success": "Assessments as a bulk updated successfully!"}
    ASSESSMENT_TERMS_CONTENT_BULK_UPDATE_SUCCESS = {"success": "Assessment terms content updated as a bulk successfully!"}
    ASSESSMENT_DELETE_SUCCESS = {"success": "Assessment deleted successfully!"}

    ASSESSMENT_META_DATA = {"success": "Assessment meta data retrieved successfully!"}
    QUESTION_META_DATA = {"success": "Question meta data retrieved successfully!"}
    QUESTION_STAT_DATA = {"success": "Question statistics data retrieved successfully!"}

    # candidate schema
    CANDIDATE_ANSWER_CREATE_SUCCESS = {
        "success": "Candidate answer created successfully!"
    }
    CANDIDATE_ANSWERS_SAVE_SUCCESS = {
        "success": "All candidate answers saved successfully!"
    }
    CANDIDATE_GRADE_SAVE_SUCCESS = {
        "success": "All candidate grade saved successfully!"
    }
    GRADE_REQUEST_SENT_SUCCESS = {
        "success": "Grade request sent successfully!"
    }
    CANDIDATE_ANSWER_UPDATE_SUCCESS = {
        "success": "Candidate answer updated successfully!"
    }
    CANDIDATE_ANSWER_DELETE_SUCCESS = {
        "success": "Candidate answer deleted successfully!"
    }
    CANDIDATE_ANSWERS_GRADE_SUCCESS = {
        "success": "Candidate Answers Graded Successfully!"
    }
    CANDIDATE_ANSWERS_SELF_GRADE_SUCCESS = {
        "success": "Candidate Answers Self Graded Successfully!"
    }
    CANDIDATE_ANSWERS_NOT_GRADED_RETRIEVE_SUCCESS = {
        "success": "Candidate Answers Not_Graded Retrieved Successfully!"
    }
    CANDIDATE_ANSWERS_GRADED_RETRIEVE_SUCCESS = {
        "success": "Candidate Answers Graded Retrieved Successfully!"
    }
    CANDIDATE_ANSWERS_BY_ASSESSMENT_ID_RETRIEVE_SUCCESS = {
        "success": "Candidate Answers by Assessment ID Retrieved Successfully!"
    }
    CANDIDATE_ANSWERS_BY_CANDIDATE_ID_RETRIEVE_SUCCESS = {
        "success": "Candidate Answers by Candidate ID Retrieved Successfully!"
    }
    TEACHER_GRADE_REPORTS_RETRIEVE_SUCCESS = {
        "success": "Teacher Grade Reports Retrieved Successfully!"
    }
    CANDIDATE_EXAM_FINISH_SUCCESS = {"success": "Candidate paper finished successfully!"}
    ALL_CANDIDATE_EXAM_QUESTIONS_RETRIEVE_SUCCESS = {
        "success": "All candidate paper questions retrieved successfully!"
    }
    CANDIDATE_EXAMS_TOTAL_COUNT_RETRIEVE_SUCCESS = {
        "success": "Total candidate papers count retrieved successfully!"
    }
    TOTAL_ASSESSMENTS_COUNT_FOR_USER_RETRIEVE_SUCCESS = {
        "success": "Total candidate assessments count for user retrieved successfully!"
    }
    ALL_FILTERED_ENROLLED_NODE_CHILD_EXAMS_RETRIEVE_SUCCESS = {
        "success": "All filtered enrolled candidate child papers under a node by added by user retrieved successfully!"
    }
    ALL_FILTERED_ENROLLED_NODE_CHILD_EXAMS_FOR_PARENT_RETRIEVE_SUCCESS = {
        "success": "All filtered enrolled candidate child papers under a node for a parent retrieved successfully!"
    }
    EXAM_CANDIDATE_VALIDATE_SUCCESS = {
        "error": "Exam candidate validated successfully!"
    }
    ALL_VALIDATED_CANDIDATE_EXAMS_RETRIEVE_SUCCESS = {
        "error": "All validated candidate papers retrieved successfully!"
    }
    ALL_CHILD_CANDIDATE_EXAMS_RETRIEVE_SUCCESS = {
        "error": "All child candidate papers retrieved successfully!"
    }
    ALL_ENROLLED_CANDIDATE_EXAMS_FOR_NODE_STUDENT_RETRIEVE_SUCCESS = {
        "success": "All enrolled candidate papers under a node for a student retrieved successfully!"
    }
    ALL_ENROLLED_NODE_CANDIDATE_CHILD_EXAMS_FOR_PARENT_RETRIEVE_SUCCESS = {
        "success": "All enrolled candidate child papers under a node for a parent retrieved successfully!"
    }
    ALL_ENROLLED_NODE_CANDIDATE_CHILD_EXAMS_BY_ADDED_BY_USER_RETRIEVE_SUCCESS = {
        "success": "All enrolled candidate papers under a node by added by user retrieved successfully!"
    }

    CANDIDATE_GRADE_REPORT_CREATE_SUCCESS = {
        "success": "Candidate grade report created successfully!"
    }
    TEACHER_GRADE_REPORT_CREATE_SUCCESS = {
        "success": "Teacher grade report created successfully!"
    }
    CANDIDATE_GRADE_REPORT_FINALIZE_SUCCESS = {
        "success": "Candidate grade report finalized successfully!"
    }
    CANDIDATE_AUTO_GRADE_REPORT_FINALIZE_SUCCESS = {
        "success": "Candidate auto grade report finalized successfully!"
    }
    TEACHER_GRADE_REPORT_FINALIZE_SUCCESS = {
        "success": "Teacher grade report finalized successfully!"
    }
    CANDIDATE_GRADE_REPORT_SELF_FINALIZE_SUCCESS = {
        "success": "Candidate grade report self finalized successfully!"
    }
    ALL_CANDIDATE_REPORTS_FINALIZE_SUCCESS = {
        "success": "All candidate grade reports finalized successfully!"
    }
    CANDIDATE_GRADE_REPORT_BY_ID_RETRIEVE_SUCCESS = {
        "success": "Candidate grade report by ID retrieved successfully!"
    }
    TEACHER_GRADE_REPORT_BY_ID_RETRIEVE_SUCCESS = {
        "success": "Teacher grade report by ID retrieved successfully!"
    }
    ALL_CANDIDATE_GRADE_REPORTS_BY_ASSESSMENT_ID_RETRIEVE_SUCCESS = {
        "success": "All candidate reports by assessment ID retrieved successfully!"
    }
    ALL_TEACHER_GRADE_REPORTS_BY_ASSESSMENT_ID_RETRIEVE_SUCCESS = {
        "success": "All teacher reports by assessment ID retrieved successfully!"
    }
    ALL_CANDIDATE_GRADE_REPORTS_BY_STATUS_RETRIEVE_SUCCESS = {
        "success": "All candidate reports by status retrieved successfully!"
    }

    CANDIDATE_GRADE_SCALE_CREATE_SUCCESS = {
        "success": "Candidate grade scale created successfully!"
    }
    ALL_CANDIDATE_GRADE_SCALES_RETRIEVE_SUCCESS = {
        "success": "All candidate grade scales retrieved successfully!"
    }
    CANDIDATE_GRADE_SCALE_UPDATE_SUCCESS = {
        "success": "Candidate grade scale updated successfully!"
    }
    CANDIDATE_GRADE_SCALE_DELETE_SUCCESS = {
        "success": "Candidate grade scale deleted successfully!"
    }

    ALL_CANDIDATE_SCHEDULES_RETRIEVE_SUCCESS = {
        "success": "All candidate schedules retrieved successfully!"
    }
    ALL_CANDIDATE_ATTEMPTS_RETRIEVE_SUCCESS = {
        "success": "All candidate attempts retrieved successfully!"
    }

    CANDIDATE_TO_ASSESSMENT_ADD_SUCCESS = {
        "success": "Candidate added to assessment successfully!"
    }
    CANDIDATES_BULK_ADD_SUCCESS = {"success": "Candidates are added successfully!"}
    ALL_CANDIDATES_RETRIEVE_SUCCESS = {"success": "Candidates retrieved successfully!"}
    CANDIDATE_BY_ID_RETRIEVE_SUCCESS = {
        "success": "Candidate by ID retrieved successfully!"
    }
    CANDIDATE_UPDATE_SUCCESS = {"success": "Candidate updated successfully!"}
    CANDIDATE_SCHEDULE_UPDATE_SUCCESS = {"success": "Paper schedule updated successfully!"}
    CANDIDATE_SCHEDULE_BULK_UPDATE_SUCCESS = {"success": "Paper schedules for selected candidates updated successfully!"}
    CANDIDATE_ATTEMPT_UPDATE_SUCCESS = {"success": "Paper total no of attempts updated successfully!"}
    CANDIDATE_ATTEMPT_BULK_UPDATE_SUCCESS = {"success": "Paper attempts for selected candidates updated successfully!"}
    CANDIDATES_ADD_EDIT_SUCCESS = {
        "success": "Candidates are added/edited successfully!"
    }
    CANDIDATE_DELETE_SUCCESS = {"success": "Candidate Deleted Successfully!"}
    ALL_EXAMS_FOR_CANDIDATE_RETRIEVE_SUCCESS = {
        "success": "All papers for candidate retrieved successfully!"
    }
    ALL_EXAMS_FOR_STUDENT_RETRIEVE_SUCCESS = {
        "success": "All papers for student retrieved successfully!"
    }
    ALL_STUDENTS_FOR_EXAM_RETRIEVE_SUCCESS = {
        "success": "All students for exam retrieved successfully!"
    }
    ALL_ATTEMPTS_FOR_EXAM_FOR_STUDENT_RETRIEVE_SUCCESS = {
        "success": "All attempts for exam for student retrieved successfully!"
    }
    ALL_CANDIDATES_BY_ASSESSMENT_ID_RETRIEVE_SUCCESS = {
        "success": "All candidates by assessment ID retrieved successfully!"
    }
    SELECTED_ENROLLED_PAPERS_DELETE_SUCCESS = {
        "success": "Selected enrolled list of papers deleted successfully!"
    }
    ALL_FILTERED_BY_STATUS_CANDIDATE_EXAMS_TOTAL_COUNT_RETRIEVE_SUCCESS = {
        "success": "All papers total count for candidate filtered by status retrieved successfully!"
    }
    
    #crm field list
    ALL_FIELDS_RETRIEVE_SUCCESS = {
        "success": "All fields retrieved successfully!"
    }
    ALL_SAVED_FILTERS_RETRIEVE_SUCCESS = {
        "success": "All saved filters retrieved successfully!"
    }
    ALL_OPERATIONS_RETRIEVE_SUCCESS = {
        "success": "All operations retrieved successfully!"
    }
    ALL_COMPERSIONS_RETRIEVE_SUCCESS = {
        "success": "All compersions retrieved successfully!"
    }
    ALL_CONDITIONS_RETRIEVE_SUCCESS = {
        "success": "All conditions retrieved successfully!"
    }
    ALL_LIST_ITEM_RETRIEVE_SUCCESS = {
        "success": "All list item retrieved successfully!"
    }
    LIST_ITEM_RETRIVED_SUCCESS = {
        "success" : "list item retrieved successfully!"
    }
    ALL_CRM_USERS_RETRIEVE_SUCCESS = {
        "success": "All crm users retrieved successfully!"
    }
    CRM_UPDATE_SUCCESS = {"success": "Crm search updated successfully!"}
    CRM_BLOCK_UPDATE_SUCCESS = {"success": "Ticket updated successfully!"}
    CRM_SEARCH_EXECUTION_SUCCESS = {"success": "search exrcution successfully!"}
    CRM_BLOCK_RETRIVE_SUCCESS = {"success": "Block Retrive successfully!"}
    CRM_BLOCK_DELETED_SUCCESS = {"success": "Block Deleted successfully!"}
    ALL_CRM_USERS_RETRIEVE_SUCCESS = {
        "success": "All crm users retrieved successfully!"
    }
    
    REMINDERS_RETRIEVE_SUCCESS = {
        "success": "Reminders retrieved successfully!"
    }
    REMINDERS_UPDATE_SUCCESS = {
        "success": "Reminders updated successfully!"
    }

    # user_management schema
    ROLE_CREATE_SUCCESS = {"success": "Role added successfully!"}
    ROLES_RETRIEVE_SUCCESS = {
        "success": "Roles retrieved successfully!"
    }
    ROLE_RETRIEVE_SUCCESS = {"success": "Role retrieved successfully!"}
    ROLE_UPDATE_SUCCESS = {"success": "Role information updated successfully!"}
    ROLE_DELETE_SUCCESS = {"success": "Role deleted successfully!"}

    USER_TYPE_CREATE_SUCCESS = {"success": "User type created successfully!"}
    USER_TYPES_RETRIEVE_SUCCESS = {
        "success": "User types retrieved successfully!"
    }
    USER_TYPE_RETRIEVE_SUCCESS = {"success": "User type retrieved successfully!"}
    USER_TYPE_UPDATE_SUCCESS = {"success": "User type updated successfully!"}
    USER_TYPE_DELETE_SUCCESS = {"success": "User type deleted successfully!"}

    STUDENT_USER_ADD_SUCCESS = {
        "success": "User management student user added successfully!"
    }
    STUDENT_USER_WIH_ASSIGNED_USER_ROLES_RETRIEVE_SUCCESS = {
        "success": "User management student user with assigned user roles retrieved successfully!"
    }
    ALL_STUDENT_USERS_WITH_USER_ROLES_RETRIEVE_SUCCESS = {
        "success": "User management all student users with respective user roles retrieved successfully!"
    }
    STUDENT_USERS_FOR_STUDENT_IDS_RETRIEVE_SUCCESS = {
        "success": "User management all student users for student_ids retrieved successfully!"
    }
    STUDENT_USER_BY_STUDENT_ID_AND_TABLE_LOG_ID_RETRIEVE_SUCCESS = {
        "success": "User management student user by student_id and table_log_id retrieved successfully!"
    }
    STUDENT_USER_UPDATE_SUCCESS = {
        "success": "User management student user updated successfully!"
    }
    STUDENT_USERS_USER_ROLES_BULK_ADD_SUCCESS = {
        "success": "User management student users and respective student user roles added as a bulk successfully!"
    }
    STUDENT_USER_AGREEMENT_STATUS_UPDATE_SUCCESS = {
        "success": "User management student user agreement status updated successfully!"
    }
    STUDENT_USERS_LIST_WITH_USER_ROLES_RETRIEVE_SUCCESS = {
        "success": "User management student users list with respective user roles retrieved successfully!"
    }

    STUDENT_USER_ROLE_ADD_SUCCESS = {
        "success": "User management student user role added successfully!"
    }
    STUDENT_USER_ROLES_BULK_ADD_SUCCESS = {
        "success": "User management bulk student user roles added successfully!"
    }
    STUDENT_USER_ROLE_RETRIEVE_SUCCESS = {
        "success": "User management student user role retrieved successfully!"
    }
    ALL_STUDENT_USER_ROLES_WITH_USERS_RETRIEVE_SUCCESS = {
        "success": "User management all student user roles with users retrieved successfully!"
    }

    STAFF_USER_ADD_SUCCESS = {
        "success": "User management staff user added successfully!"
    }
    STAFF_USER_WITH_ASSIGNED_USER_ROLES_RETRIEVE_SUCCESS = {
        "success": "User management staff user with assigned user roles retrieved successfully!"
    }
    ALL_STAFF_USERS_WITH_USER_ROLES_RETRIEVE_SUCCESS = {
        "success": "User management all staff users with respective user roles retrieved successfully!"
    }
    STAFF_USER_BY_TABLE_LOG_ID_AND_STAFF_ID_WITH_USER_ROLE_RETRIEVE_SUCCESS = {
        "success": "User management staff user by table_log_id and staff_id with respective user role retrieved successfully!"
    }
    STAFF_USER_UPDATE_SUCCESS = {
        "success": "User management staff user updated successfully!"
    }
    STAFF_USER_AGREEMENT_STATUS_UPDATE_SUCCESS = {
        "success": "User management staff user agreement status updated successfully!"
    }

    STAFF_USER_ROLE_ADD_SUCCESS = {
        "success": "User management staff user role added successfully!"
    }
    STAFF_USER_ROLES_BULK_ADD_SUCCESS = {
        "success": "User management bulk staff user roles added successfully!"
    }
    STAFF_USER_ROLE_RETRIEVE_SUCCESS = {
        "success": "User management staff user role retrieved successfully!"
    }
    ALL_STAFF_USER_ROLES_WITH_USERS_RETRIEVE_SUCCESS = {
        "success": "User management all staff user roles with users retrieved successfully!"
    }
    STAFF_USER_ROLE_DELETE_SUCCESS = {
        "success": "User management staff user role deleted successfully!"
    }

    STAFF_USER_ROLE_UPDATE_SUCCESS = {
        "success": "User management staff user role updated successfully!"
    }

    ALL_USER_ACCEPT_TERMS_RETRIEVE_SUCCESS = {
        "success": "All user accept terms retrieved successfully!"
    }
    USER_ACCEPT_TERMS_FOR_LANGUAGE_RETRIEVE_SUCCESS = {
        "success": "User accept terms for the language retrieved successfully!"
    }
    USER_ACCEPT_TERMS_FOR_LANGUAGE_CREATE_SUCCESS = {
        "success": "User accept terms for the language created successfully!"
    }
    USER_ACCEPT_TERMS_FOR_LANGUAGE_UPDATE_SUCCESS = {
        "success": "User accept terms for the language updated successfully!"
    }

    # about_us schema
    ABOUT_US_ADD_SUCCESS = {"success": "About us added successfully!"}
    ABOUT_US_RETRIEVE_SUCCESS = {
        "success": "All about us details retrieved successfully!"
    }
    ABOUT_US_UPDATE_SUCCESS = {"success": "About us updated successfully!"}

    # chat schema
    CHAT_CREATE_SUCCESS = {"success": "New chat created successfully!"}
    ALL_CHATS_FOR_NODE_USER_RETRIEVE_SUCCESS = {
        "success": "All chats for node and login user retrieved successfully!"
    }
    ALL_CHAT_MEMBERS_FOR_NODE_FORM_RETRIEVE_SUCCESS = {
        "success": "All chat members for node form retrieved successfully!"
    }

    # announcement schema
    ANNOUNCEMENT_ADD_SUCCESS = {"success": "New announcement added successfully!"}
    ALL_ANNOUNCEMENTS_BULK_ADD_SUCCESS = {
        "success": "New announcements added as a bulk successfully!"
    }
    TEACHER_PAYMENT_ADD_SUCCESS = {"success": "New teacher added for payment successfully!"}
    TEACHER_PAYMENT_LIST_FETCH_SUCCESS = {"success": "Teachers payment list retrived successfully!"}
    TEACHER_HOUR_CAPTURE_ADD_SUCCESS = {"success": "Teacher hour capture added successfully!"}

    ALL_ADMIN_DASHBOARD_ANNOUNCEMENTS_RETRIEVE_SUCCESS = {
        "success": "All admin dashboard announcements retrieved successfully!"
    }
    ALL_ANNOUNCEMENTS_RETRIEVE_SUCCESS = {
        "success": "All announcements retrieved successfully!"
    }
    ANNOUNCEMENT_RETRIEVE_SUCCESS = {"success": "Announcement retrieved successfully!"}
    ANNOUNCEMENT_DELETE_SUCCESS = {"success": "Announcement deleted successfully!"}
    NOTIFICATION_ADD_SEND_SUCCESS = {
        "success": "New notification added and sent successfully!"
    }
    NOTIFICATIONS_RETRIEVE_SUCCESS = {
        "success": "All notifications retrieved successfully!"
    }
    NOTIFICATION_RETRIEVE_SUCCESS = {"success": "Notification retrieved successfully!"}
    NOTIFICATION_DELETE_SUCCESS = {"success": "Notification deleted successfully!"}
    # cgc annoucement
    ALL_CGC_ANNOUNCEMENTS_RETRIEVE_SUCCESS = {
        "success": "All cgc announcements retrieved successfully!"
    }

    # attendance schema
    ATTENDANCE_ADD_SUCCESS = {"success": "New attendance added successfully!"}
    ATTENDANCE_QR_ADD_SUCCESS = {"success": "New attendance QR added successfully!"}
    ALL_ATTENDED_STUDENTS_RETRIEVE_SUCCESS = {
        "success": "All attended enrolled students retrieved successfully!"
    }
    ATTENDANCE_RETRIEVE_SUCCESS = {"success": "Attendance retrieved successfully!"}
    ALL_STUDENT_ATTENDANCES_RETRIEVE_SUCCESS = {
        "success": "All student attendances retrieved successfully!"
    }
    ATTENDANCE_DELETE_SUCCESS = {"success": "Attendance deleted successfully!"}

    # attribute schema
    ORGANIZATION_ADD_SUCCESS = {"success": "New organization added successfully!"}
    ORGANIZATIONS_RETRIEVE_SUCCESS = {
        "success": "All organizations retrieved successfully!"
    }
    ORGANIZATION_RETRIEVE_SUCCESS = {"success": "Organization retrieved successfully!"}
    ORGANIZATION_UPDATE_SUCCESS = {
        "success": "Organization information updated successfully!"
    }
    ORGANIZATION_DELETE_SUCCESS = {"success": "Organization deleted successfully!"}

    # calendar schema
    CALENDAR_EVENT_ADD_SUCCESS = {"success": "New calendar event added successfully!"}
    CALENDAR_EVENT_TITLES_AND_START_DATES_RETRIEVE_SUCCESS = {
        "success": "All calendar event titles and start dates retrieved successfully!"
    }
    CALENDAR_EVENTS_RETRIEVE_SUCCESS = {
        "success": "Calendar events retrieved successfully!"
    }
    CALENDAR_EVENT_RETRIEVE_SUCCESS = {
        "success": "Calendar event retrieved successfully!"
    }
    CALENDAR_EVENT_AVAILABLE_NODE_MIDS_RETRIEVE_SUCCESS = {
        "success": "All calendar event available node_mids retrieved successfully!!"
    }
    CALENDAR_EVENT_UPDATE_SUCCESS = {
        "success": "Calendar event information updated successfully!"
    }
    CALENDAR_EVENT_DELETE_SUCCESS = {"success": "Calendar event deleted successfully!"}
    PERSONAL_CALENDAR_EVENTS_RETRIEVE_SUCCESS = {
        "success": "Calendar personal events retrieved successfully!"
    }
    PERSONAL_CALENDAR_EVENTS_UNDER_DIFFERENT_NODES_RETRIEVE_SUCCESS = {
        "success": "All calendar events from different node IDs retrieved successfully!!"
    }
    CALENDAR_EVENTS_BY_NODE_ID_RETRIEVE_SUCCESS = {
        "success": "Calendar events by node_mid retrieved successfully!!"
    }

    # email_settings schema
    EMAIL_TEMPLATE_ADD_SUCCESS = {"success": "New email template added successfully!"}
    EMAIL_TEMPLATES_RETRIEVE_SUCCESS = {
        "success": "All email templates retrieved successfully!"
    }
    EMAIL_TEMPLATE_RETRIEVE_SUCCESS = {
        "success": "Email template retrieved successfully!"
    }
    EMAIL_TEMPLATE_UPDATE_SUCCESS = {"success": "Email template updated successfully!"}
    EMAIL_TEMPLATE_DELETE_SUCCESS = {"success": "Email template deleted successfully!"}

    # enrollment schema
    STUDENT_ENROLLMENT_ADD_SUCCESS = {
        "success": "New student enrollment added successfully!"
    }
    TEACHER_ENROLLMENT_ADD_SUCCESS = {
        "success": "New teacher enrollment added successfully!"
    }
    STUDENT_ENROLLMENTS_RETRIEVE_SUCCESS = {
        "success": "All student enrollments retrieved successfully!"
    }
    TEACHER_ENROLLMENTS_RETRIEVE_SUCCESS = {
        "success": "All teacher enrollments retrieved successfully!"
    }
    STUDENT_ENROLLMENT_UPDATE_SUCCESS = {
        "success": "Student enrollment details updated successfully!"
    }
    TEACHER_ENROLLMENT_UPDATE_SUCCESS = {
        "success": "Teacher enrollment details updated successfully!"
    }
    STUDENT_ENROLLMENT_DELETE_SUCCESS = {
        "success": "Student enrollment details deleted successfully!"
    }
    DOCUMENT_TYPE_DELETE_SUCCESS = {
        "success": "Document type deleted successfully!"
    }
    CONTENT_DELETE_SUCCESS = {
        "success": "Content deleted successfully!"}
    TEACHER_ENROLLMENT_DELETE_SUCCESS = {
        "success": "Teacher enrollment details deleted successfully!"
    }

    # feedback schema
    FEEDBACK_ADD_SUCCESS = {"success": "New feedback added successfully!"}
    FEEDBACKS_FOR_STUDENT_RETRIEVE_SUCCESS = {
        "success": "All feedbacks for student retrieved successfully!"
    }
    FEEDBACK_RETRIEVE_SUCCESS = {"success": "Feedback retrieved successfully!"}
    FEEDBACK_DELETE_SUCCESS = {"success": "Feedback deleted successfully!"}

    # h_tree schema
    FORM_LISTS_RETRIEVE_SUCCESS = {"success": "All form lists retrieved successfully!"}
    FORM_ATTACHMENT_LISTS_RETRIEVE_SUCCESS = {
        "success": "Form attachment lists retrieved successfully!"
    }
    FORM_LINK_ATTACHMENT_LISTS_RETRIEVE_SUCCESS = {
        "success": "Form  Link attachment lists retrieved successfully!"
    }
    DROPDOWN_FORM_LISTS_RETRIEVE_SUCCESS = {
        "success": "All dropdown form lists retrieved successfully!"
    }
    MEMBERS_RETRIEVE_SUCCESS = {
        "success": "All members for form retrieved successfully!"
    }
    FORM_ATTACHMENT_ADD_SUCCESS = {"success": "Form attachment added successfully!"}
    FORM_ATTACHMENT_UPDATE_SUCCESS = {
        "success": "Form attachment updated successfully!"
    }
    FORM_ATTACHMENT_DELETE_SUCCESS = {
        "success": "Form attachment deleted successfully!"
    }
    FORM_DISPLAY_TITLE_RETRIEVE_SUCCESS = {
        "success": "Form display title retrieved successfully!"
    }
    NODE_MIDS_WITH_FORM_DISPLAY_TITLES_RETRIEVE_SUCCESS = {
        "success": "Node mids with form display titles retrieved successfully!"
    }
    ATTACH_DROPDOWN_ON_FORM_SUCCESS = {
        "success": "Dropdown on form attached successfully!"
    }
    UPDATE_DROPDOWN_ON_FORM_SUCCESS = {
        "success": "Dropdown on form updated successfully!"
    }
    REMOVE_DROPDOWN_ON_FORM_SUCCESS = {
        "success": "Dropdown on form removed successfully!"
    }
    NODE_FORM_PRIVILEGE_RETRIEVE_SUCCESS = {
        "success": "Privileges for node form retrieved successfully!"
    }
    NODE_PRIVILEGES_RETRIEVE_SUCCESS = {
        "success": "Privileges for node retrieved successfully!"
    }
    FORM_ROLE_PRIVILEGES_RETRIEVE_SUCCESS = {
        "success": "Role privileges for form retrieved successfully!"
    }
    NODE_ROLE_PRIVILEGES_RETRIEVE_SUCCESS = {
        "success": "Role privileges for node retrieved successfully!"
    }
    RECORD_RESTRICTIONS_RETRIEVE_SUCCESS = {
        "success": "Record restrictions retrieved successfully!"
    }
    FORM_DISPLAY_PRIORITIES_RETRIEVE_SUCCESS = {
        "success": "Form display priorities retrieved successfully!"
    }
    PRIVILEGE_STATUSES_RETRIEVE_SUCCESS = {
        "success": "Privilege statuses retrieved successfully!"
    }
    ADD_UPDATE_NODE_FORM_PRIVILEGE_SUCCESS = {
        "success": "Node form privilege added or updated successfully!"
    }
    DELETE_NODE_FORM_PRIVILEGE_SUCCESS = {
        "success": "Node form privilege deleted successfully!"
    }
    ADD_UPDATE_NODE_PRIVILEGE_SUCCESS = {
        "success": "Node privilege added or updated successfully!"
    }
    DELETE_NODE_PRIVILEGE_SUCCESS = {"success": "Node privilege deleted successfully!"}
    LINK_FORM_ADDED_SUCCESS = {"success": "Link form added successfully!"}

    HIERARCHY_NODES_RETRIEVE_SUCCESS = {
        "success": "Hierarchy nodes retrieved successfully!"
    }
    SITE_MAP_RETRIEVE_SUCCESS = {"success": "Site map retrieved successfully!"}
    ATTENDANCE_FORM_RETRIEVE_SUCCESS = {
        "success": "Attendance form retrieved successfully"
    }
    HIERARCHY_LIST_RETRIEVE_SUCCESS = {
        "success": "Hierarchy list retrieved successfully!"
    }
    HIERARCHY_FORMS_RETRIEVE_SUCCESS = {
        "success": "Hierarchy forms retrieved successfully!"
    }
    HIERARCHY_NODE_ADD_SUCCESS = {"success": "Hierarchy node added successfully!"}
    HIERARCHY_NODE_UPDATE_SUCCESS = {"success": "Hierarchy node updated successfully!"}
    HIERARCHY_NODE_DELETE_SUCCESS = {"success": "Hierarchy node deleted successfully!"}
    REGISTRATION_INFO_RETRIEVE_SUCCESS = {
        "success": "Registration information of user retrieved successfully!"
    }
    DASHBOARD_CONTENT_RETRIEVE_SUCCESS = {
        "success": "Dashboard content of user retrieved successfully!"
    }
    ENROLLMENT_INFO_RETRIEVE_SUCCESS = {
        "success": "Enrollment information of user retrieved successfully!"
    }
    CALENDAR_CONTENT_RETRIEVE_SUCCESS = {
        "success": "Calendar content of user retrieved successfully!"
    }
    DASHBOARD_STATISTICS_RETRIEVE_SUCCESS = {
        "success": "Dashboard statistics of user retrieved successfully!"
    }
    REMINDERS_RETRIEVE_SUCCESS = {
        "success": "Reminders retrieved successfully!"
    }
    REMINDERS_UPDATE_SUCCESS = {
        "success": "Reminders updated successfully!"
    }
    USER_TYPE_INFO_RETRIEVE_SUCCESS = {
        "success": "User type information of user retrieved successfully!"
    }
    FORM_TYPE_ADD_SUCCESS = {"success": "New form type added successfully!"}
    ALL_FORM_TYPES_RETRIEVE_SUCCESS = {"success": "All form types retrieved successfully!"}
    FORM_TYPE_UPDATE_SUCCESS = {"success": "Form type updated successfully!"}
    FORM_TYPE_DELETE_SUCCESS = {"success": "Form type deleted successfully!"}
    TABLE_LOG_ADD_SUCCESS = {"success": "New group type added successfully!"}
    ALL_TABLE_LOGS_RETRIEVE_SUCCESS = {"success": "All group types retrieved successfully!"}
    TABLE_LOG_UPDATE_SUCCESS = {"success": "Group type updated successfully!"}
    TABLE_LOG_DELETE_SUCCESS = {"success": "Group type deleted successfully!"}
    FORM_LIST_ADD_SUCCESS = {"success": "New form list added successfully!"}
    ALL_FORM_LISTS_RETRIEVE_SUCCESS = {"success": "All form lists retrieved successfully!"}
    FORM_LIST_UPDATE_SUCCESS = {"success": "Form list updated successfully!"}
    FORM_LIST_DELETE_SUCCESS = {"success": "Form list deleted successfully!"}
    TABLE_DISPLAY_FIELD_ADD_SUCCESS = {"success": "New table display field added successfully!"}
    ALL_TABLE_DISPLAY_FIELDS_RETRIEVE_SUCCESS = {"success": "All table display fields retrieved successfully!"}
    ALL_TABLE_COLUMNS_RETRIEVE_SUCCESS = {"success": "All table columns retrieved successfully!"}
    TABLE_DISPLAY_FIELD_UPDATE_SUCCESS = {"success": "Table display field updated successfully!"}
    TABLE_DISPLAY_FIELD_DELETE_SUCCESS = {"success": "Table display field deleted successfully!"}
    TABLE_MAP_ADD_SUCCESS = {"success": "New table map added successfully!"}
    ALL_TABLE_MAPS_RETRIEVE_SUCCESS = {"success": "All table maps retrieved successfully!"}
    TABLE_MAP_UPDATE_SUCCESS = {"success": "Table map updated successfully!"}
    TABLE_MAP_DELETE_SUCCESS = {"success": "Table map deleted successfully!"}

    # lms schema
    AZURE_MANAGE_STORAGE_SAS_TOKEN_RETRIEVE_SUCCESS = {
        "success": "Azure manage storage SAS token retrieved successfully!!"
    }
    DOCUMENT_ADD_SUCCESS = {"success": "New document added successfully!"}
    DOCUMENT_TOPIC_ADD_SUCCESS = {"success": "New topic added successfully!"}
    DOCUMENT_TYPE_ADD_SUCCESS = {"success": "New document type added successfully!"}
    CONTENT_ADD_SUCCESS = {"success": "New content added successfully!"}
    DEADLINE_ADD_SUCCESS = {"success": "New deadline added successfully!"}
    DOCUMENTS_RETRIEVE_SUCCESS = {
        "success": "All documents by container id retrieved successfully!"
    }
    DEADLINE_RETRIEVE_SUCCESS = {
        "success": "All deadline by container id retrieved successfully!"
    }
    DOCUMENT_UPDATE_SUCCESS = {"success": "Document information updated successfully!"}
    DOCUMENT_TOPIC_UPDATE_SUCCESS = {"success": "Topic information updated successfully!"}
    DOCUMENT_TYPE_UPDATE_SUCCESS = {"success": "Document type information updated successfully!"}
    DOCUMENT_TYPES_RETRIVED_SUCCESS = {
        "success": "All document types retrieved successfully!" }
    CONTENTS_RETRIEVE_SUCCESS = {
        "success": "All contents retrieved successfully!" }
    CONTENT_UPDATE_SUCCESS = {"success": "Content information updated successfully!"}
    
    TOPICS_RETRIEVE_SUCCESS = {"success": "All topics by container id retrieved successfully!" }
    DOCUMENT_TOPIC_RETRIVE_SUCCESS = {"success": "Topic retrieved successfully!" }
    CONTENTS_RETRIEVE_SUCCESS ={ "success": "All contents retrieved successfully!" }
    DEADLINE_UPDATE_SUCCESS = {"success": "Deadline information updated successfully!"}
    DOCUMENT_DELETE_SUCCESS = {"success": "Document deleted successfully!"}
    DOCUMENT_TOPIC_DELETE_SUCCESS = {"success": "Topic with Documents deleted successfully!"}
    DEADLINE_NOT_FOUND = {"success": "Deadline not found!"}

    # video schema
    VIDEO_ADD_SUCCESS = {"success": "New video added successfully!"}
    VIDEO_RETRIEVE_SUCCESS = {"success": "Video retrieved successfully!"}
    ALL_VIDEOS_RETRIEVE_SUCCESS = {"success": "All videos retrieved successfully!"}
    VIDEO_UPDATE_SUCCESS = {"success": "Video updated successfully!"}
    VIDEO_DELETE_SUCCESS = {"success": "Video deleted successfully!"}
    VIDEO_TOPIC_ADD_SUCCESS = {"success": "New video topic added successfully!"}
    VIDEO_TOPIC_UPDATE_SUCCESS = {"success": "Video topic updated successfully!"}
    VIDEO_TOPICS_RETRIEVE_SUCCESS = {"success": "All video topics retrieved successfully!"}
    VIDEO_TOPIC_DELETE_SUCCESS = {"success": "Video topic deleted successfully!"}
    
    # video progress schema
    VIDEO_PROGRESS_ADD_SUCCESS = {"success": "New video progress added successfully!"} 
    VIDEO_PROGRESS_RETRIEVE_SUCCESS = {
        "success": "Video progress retrieved successfully!" }
    ALL_VIDEO_PROGRESS_RETRIEVE_SUCCESS = {
        "success": "All video progress retrieved successfully!" }
    VIDEO_PROGRESS_UPDATE_SUCCESS = {
        "success": "Video progress updated successfully!" }     
    VIDEO_PROGRESS_DELETE_SUCCESS = {
        "success": "Video progress deleted successfully!" }
    TOPIC_PROGGRESS_RETRIEVE_SUCCESS = {
        "success": "Topic progress retrieved successfully!" }
    
    # mark_sheet schema
    ALL_MEMBERS_RETRIEVE_SUCCESS = {"success": "All users retrieved successfully!"}
    STUDENT_MARKS_RETRIEVE_SUCCCESS = {
        "success": "Marks of a student by mark type id and stu_id retrieved successfully!"
    }
    ALL_STUDENTS_MARKS_RETRIEVE_SUCCCESS = {
        "success": "Marks of all students by mark type id retrieved successfully!"
    }
    STUDENT_MARKS_ADD_SUCCESS = {"success": "Student marks added successfully!"}
    STUDENT_MARKS_UPDATE_SUCCESS = {"success": "Student marks updated successfully!"}
    CRM_UPDATE_SUCCESS = {"success": "Crm search updated successfully!"}
    CRM_BLOCK_UPDATE_SUCCESS = {"success": "Ticket updated successfully!"}
    CRM_SEARCH_EXECUTION_SUCCESS = {"success": "search exrcution successfully!"}
    CRM_BLOCK_RETRIVE_SUCCESS = {"success": "Block Retrive successfully!"}
    CRM_BLOCK_DELETED_SUCCESS = {"success": "Block Deleted successfully!"}
    FEEDBACK_SAVE_SUCCESS = {"success": "Student feedback saved successfully!"}
    CHECK_LIST_SAVE_SUCCESS = {"success": "Student check list saved successfully!"}
    MARKS_TYPES_RETRIEVE_SUCCCESS = {
        "success": "All marks types retrieved successfully!"
    }
    STUDENT_MARKS_TYPE_ADD_SUCCESS = {
        "success": "Student marks type added successfully!"
    }
    MODULE_SUBJECT_ADD_SUCCESS = {"success": "New module subject added successfully!"}
    OVERALL_COMMENT_ADD_SUCCESS = {"success": "overall comment added successfully!"}
    OVERALL_COMMENT_UPDATE_SUCCESS = {
        "success": "Overall comment updated successfully!"
    }
    OVERALL_COMMENT_RETRIEVE_SUCCESS = {
        "success": "Overall comment retrived successfully!"
    }
    MODULE_SUBJECTS_BULK_ADD_SUCCESS = {
        "success": "New module subjects added as a bulk successfully!"
    }
    ALL_MODULE_SUBJECTS_RETRIEVE_SUCCESS = {
        "success": "All module subjects retrieved successfully!"
    }
    MODULE_SUBJECT_RETRIEVE_SUCCESS = {
        "success": "Module subject retrieved successfully!"
    }
    ALL_REPORTS_RETRIEVE_SUCCESS = {"success": "All Reports retrieved successfully!"}
    ALL_REPORTS_OVERVIEW_SUCCESS = {
        "success": "All Reports overview retrieved successfully!"
    }

    #evaluate_a
    ITEM_ADD_SUCCESS = {"success": "New item added successfully!"}
    
    FORM_ADD_SUCCESS = {"success": "New form added successfully!"}
    
    CHOICE_ADD_SUCCESS = {"success": "New choice added successfully!"}
    ALL_ITEM_RETRIEVE_SUCCESS = {
        "success": "All items retrieved successfully!"
    }
    ALL_CHOICE_RETRIEVE_SUCCESS = {
        "success": "All choices retrieved successfully!"
    }
    ALL_FORM_VIEW_RETRIVE_SUCCESS = {
       "success": "All form views retrieved successfully!"
    }
    ALL_FILLED_FORM_VIEW_RETRIVE_SUCCESS = {
       "success": "All filled form views retrieved successfully!"
    }
    # paper schema
    PAPER_ADD_SUCCESS = {"success": "New paper mapped to node successfully!"}
    PAPER_UPDATE_SUCCESS = {"success": "Paper information updated successfully!"}
    SYNC_CHANGE_SUCCESS = {"success": "Paper credit category information synced successfully!"}
    PAPER_BULK_ADD_SUCCESS = {
        "success": "Selected paper/s added successfully!"
    }
    ALL_PAPERS_MAPPED_TO_NODE_WITH_TOTAL_COUNT_RETRIEVE_SUCCESS = {
        "success": "All papers mapped to node with total count retrieved successfully!"
    }
    ALL_FILTERED_PAPERS_MAPPED_TO_NODE_WITH_TOTAL_COUNT_RETRIEVE_SUCCESS = {
        "success": "All filtered papers mapped to node with total count retrieved successfully!"
    }
    ALL_MAPPED_PAPERS_TOTAL_COUNT_RETRIEVE_SUCCESS = {
        "success": "All mapped papers total count retrieved successfully!"
    }
    ALL_PAPERS_MAPPED_TO_NODE_RETRIEVE_SUCCESS = {
        "success": "All papers mapped to node retrieved successfully!"
    }
    PAPERS_MAPPED_TO_NODE_DELETE_SUCCESS = {
        "success": "Selected paper/s removed successfully!"
    }
    ALL_TEACHERS_FOR_NODE_RETRIEVE_SUCCESS = {
        "success": "All teachers under node retrieved successfully!"
    }

    PAPER_ENROLL_TO_NODE_SUCCESS = {
        "success": "New paper enrolled to node successfully!"
    }
    PAPER_SELF_ENROLL_TO_NODE_SUCCESS = {
        "success": "New paper self enrolled to node successfully!"
    }
    PAST_PAPER_ENROLL_TO_NODE_SUCCESS = {
        "success": "New past paper enrolled to node successfully!"
    }
    ALL_ENROLLED_PAPERS_UNDER_NODE_RETRIEVE_SUCCESS = {
        "success": "All enrolled papers under node retrieved successfully!"
    }
    ALL_ENROLLED_PAPERS_TOTAL_COUNT_RETRIEVE_SUCCESS = {
        "success": "All enrolled papers total count retrieved successfully!"
    }
    ENROLLED_PAPERS_UNDER_NODE_RETRIEVE_SUCCESS = {
        "success": "Enrolled papers under node retrieved successfully!"
    }
    ALL_FILTERED_ENROLLED_PAPERS_UNDER_NODE_RETRIEVE_SUCCESS = {
        "success": "All filtered enrolled papers under node retrieved successfully!"
    }
    ALL_ENROLLED_PAPERS_UNDER_NODE_FOR_STUDENT_RETRIEVE_SUCCESS = {
        "success": "All enrolled papers under node for student retrieved successfully!"
    }
    PAPER_ENROLLED_SUCCESS = {
        "success": "You have enrolled to the paper successfully!"
    }
    PAPER_ENROLLED_FAILED = {
        "fail": "Failed to enrol the paper!"
    }

    # payment schema
    ALL_PAYMENTS_UNDER_NODE_FOR_STUDENT_RETRIEVE_SUCCESS = {
        "success": "All payments under node for student retrieved successfully!"
    }
    PAYMENT_ADD_SUCCESS = {"success": "New payment added successfully!"}
    ALL_PAID_STUDENTS_RETRIEVE_SUCCESS = {
        "success": "All paid students retrieved successfully!"
    }
    PAYMENT_DOC_DELETE_SUCCESS = {"success": "Doc details deleted successfully!"}
    PAYMENT_DOC_ADDED_SUCCESS = {"success": "Doc details added successfully!"}

    DISCOUNT_ADD_SUCCESS = {"success": "New discount added successfully!"}
    DISCOUNT_UPDATED_SUCCESS = {"success": "Discount updated successfully!"}

    ALL_AMOUNTS_UNDER_NODE_RETRIEVE_SUCCESS = {
        "success": "All amounts under node retrieved successfully!"
    }
    AMOUNT_ADD_SUCCESS = {"success": "New amount added successfully!"}
    AMOUNT_UPDATE_SUCCESS = {"success": "Amount updated successfully!"}
    DUE_DATE_UPDATE_SUCCESS = {"success": "Due date updated successfully!"}

    # progress_catchup schema
    PROGRESS_CATCHUP_ADD_SUCCESS = {
        "success": "New progress catchup added successfully!"
    }
    PROGRESS_CATCHUPS_RETRIEVE_SUCCESS = {
        "success": "All progress catchups under node retrieved successfully!"
    }
    PROGRESS_CATCHUP_DELETE_SUCCESS = {
        "success": "Progress catchup deleted successfully!"
    }
    PROGRESS_CATCHUP_UPDATE_SUCCESS = {
        "success": "Progress catchup End Date updated successfully!"
    }

    # quiz schema
    ALL_QUIZ_STUDENTS_RETRIEVE_SUCCESS = {
        "success": "All quiz students retrieved successfully!"
    }
    QUIZ_ADD_SUCCESS = {"success": "New assessment quiz mapped to node successfully!"}
    QUIZ_BULK_ADD_SUCCESS = {
        "success": "New selected assessment quizzes mapped to node as a bulk successfully!"
    }
    ALL_MAPPED_ASSESSMENT_QUIZZES_TOTAL_COUNT_RETRIEVE_SUCCESS = {
        "success": "All mapped assessment quizzes total count retrieved successfully!"
    }
    ALL_ASSESSMENT_QUIZZES_MAPPED_TO_NODE_WITH_TOTAL_COUNT_RETRIEVE_SUCCESS = {
        "success": "All assessment quizzes mapped to node with total count retrieved successfully!"
    }
    ALL_ASSESSMENT_QUIZZES_MAPPED_TO_NODE_RETRIEVE_SUCCESS = {
        "success": "All assessment quizzes mapped to node retrieved successfully!"
    }

    # registration schema
    ADMIN_ADD_SUCCESS = {"success": "New admin added successfully!"}
    ALL_ADMINS_RETRIEVE_SUCCESS = {"success": "All admins retrieved successfully!"}
    ADMIN_INFO_RETRIEVE_SUCCESS = {
        "success": "Admin information retrieved successfully!"
    }
    ADMIN_INFO_UPDATE_SUCCESS = {"success": "Admin information updated successfully!"}

    TEACHER_ADD_SUCCESS = {"success": "New teacher added successfully!"}
    ALL_TEACHERS_RETRIEVE_SUCCESS = {"success": "All teachers retrieved successfully!"}
    ALL_TEACHERS_FOR_ASSESSMENT_RETRIEVE_SUCCESS = {
        "success": "All teachers for assessment retrieved successfully!"
    }
    TEACHER_INFO_RETRIEVE_SUCCESS = {
        "success": "Teacher information retrieved successfully!"
    }
    TEACHER_FOR_ASSESSMENT_RETRIEVE_SUCCESS = {
        "success": "Teacher for assessment retrieved successfully!"
    }
    TEACHER_DETAILS_FOR_ASSESSMENT_RETRIEVE_SUCCESS = {
        "success": "Teacher details for assessment retrieved successfully!"
    }
    TEACHER_INFO_UPDATE_SUCCESS = {
        "success": "Teacher information updated successfully!"
    }

    NON_ACADEMIC_MEMBER_ADD_SUCCESS = {"success": "New non academic member added successfully!"}
    ALL_NON_ACADEMIC_MEMBERS_RETRIEVE_SUCCESS = {"success": "All non academic members retrieved successfully!"}
    INVITATION_ADD_SUCCESS = {"success": "New invitation added successfully!"}
    REGISTRATION_EMAIL_SEND_SUCCESS = {"success": "Registration email send successfully!"}
    STUDENT_UPDATE_SUCCESS = {"success": "Student updated successfully!"}
    ALL_STUDENT_INVITATIONS_RETRIEVE_SUCCESS = {
        "success": "All student invitations retrieved successfully!"
    }
    ALL_STUDENT_INVITATIONS_WITH_REFERENCE_RETRIEVE_SUCCESS = {
        "success": "All student invitations with reference retrieved successfully!"
    }
    ALL_REQUEST_FOR_STUDENTS_RETRIEVE_SUCCESS = {
        "success": "All request for students retrieved successfully!"
    }
    STUDENT_REGISTRATIONS_COUNT_RETRIEVE_SUCCESS = {
        "success": "Student registrations total count retrieved successfully!"
    }
    STUDENT_INVITATION_RETRIEVE_SUCCESS = {
        "success": "Student invitation retrieved successfully!"
    }

    REGISTRATION_ADD_SUCCESS = {"success": "New registration added successfully!"}
    VERIFICATION_EMAIL_SEND_SUCCESS = {
        "success": "Verification email sent successfully!"
    }
    INVITATION_REJECT_SUCCESS = {"success": "Invitation rejected successfully!"}

    PARENT_ADD_SUCCESS = {"success": "New parent added successfully!"}
    ALL_PARENTS_RETRIEVE_SUCCESS = {"success": "All parents retrieved successfully!"}
    ALL_STUDENTS_FOR_PARENT_RETRIEVE_SUCCESS = {
        "success": "All students for parent retrieved successfully!"
    }
    ALL_PARENT_REQUESTS_RETRIEVE_SUCCESS = {
        "success": "All parent requests retrieved successfully!"
    }
    ALL_PARENTS_FOR_STUDENT_RETRIEVE_SUCCESS = {
        "success": "All parents for student retrieved successfully!"
    }
    PARENT_INFO_RETRIEVE_SUCCESS = {
        "success": "Parent information with parent group retrieved successfully!"
    }
    PARENT_GROUP_RETRIEVE_SUCCESS = {"success": "Parent group retrieved successfully!"}
    PARENT_INFO_UPDATE_SUCCESS = {"success": "Parent information updated successfully!"}

    STUDENT_ADD_SUCCESS = {"success": "New student added successfully!"}
    ALL_STUDENTS_RETRIEVE_SUCCESS = {"success": "All students retrieved successfully!"}
    STUDENT_RETRIEVE_SUCCESS = {"success": "Student retrieved successfully!"}
    STUDENTS_BY_EMAIL_RETRIEVE_SUCCESS = {
        "success": "Students by email retrieved successfully!"
    }
    STUDENT_INFO_RETRIEVE_SUCCESS = {
        "success": "Student information retrieved successfully!"
    }
    STUDENT_INFO_UPDATE_SUCCESS = {
        "success": "Student information updated successfully!"
    }
    STUDENT_CREATE_USER_DETAIL_RETRIEVE_SUCCESS = {
        "success": "Student create user detail retrieved successfully!"
    }
    STUDENTS_LIST_RETRIEVE_SUCCESS = {
        "success": "Students list retrieved successfully!"
    }
    ALL_STUDENTS_FOR_ASSESSMENT_RETRIEVE_SUCCESS = {
        "success": "All students for assessment retrieved successfully!"
    }
    ALL_STUDENTS_WITH_REFERENCE_RETRIEVE_SUCCESS = {
        "success": "All students with reference retrieved successfully!"
    }
    STUDENT_REFERENCE_ID_RETRIEVE_SUCCESS = {
        "success": "Student reference id retrieved successfully!"
    }

    STUDENT_ADDRESS_ADD_SUCCESS = {"success": "New student address added successfully!"}
    ALL_STUDENT_ADDRESSES_RETRIEVE_SUCCESS = {
        "success": "All student addresses retrieved successfully!"
    }
    STUDENT_ADDRESS_INFO_RETRIEVE_SUCCESS = {
        "success": "Student address information retrieved successfully!"
    }
    STUDENT_ADDRESS_INFO_UPDATE_SUCCESS = {
        "success": "Student address information updated successfully!"
    }

    REGISTRATION_LIMIT_ADD_SUCCESS = {
        "success": "New registration limit added successfully!"
    }
    ALL_REGISTRATION_LIMITS_RETRIEVE_SUCCESS = {
        "success": "All registration limits retrieved successfully!"
    }
    REGISTRATION_LIMIT_INFO_UPDATE_SUCCESS = {
        "success": "Registration limit information updated successfully!"
    }

    
    # cgc_uploads schema
    CGC_DOC_DETAIL_ADD_SUCCESS = {"success": "Doc details added successfully!"}
    CGC_DOC_RETRIEVE_SUCCESS = {"success": "Doc details retrieved successfully!"}
    CGC_DOC_DELETE_SUCCESS = {"success": "Doc details deleted successfully!"}
    CGC_STUDENT_ALL_INFO_FETCH_SUCCESS = {"success": "Student all info fetched successfully!"}
    
    #uploads schema
    DOC_DETAIL_ADD_SUCCESS = {"success": "Doc details added successfully!"}
    DOC_RETRIEVE_SUCCESS = {"success": "Doc details retrieved successfully!"}
    DOC_DELETE_SUCCESS = {"success": "Doc details deleted successfully!"}
    STUDENT_ALL_INFO_FETCH_SUCCESS = {"success": "Student all info fetched successfully!"}

    # settings schema
    CITY_ADD_SUCCESS = {"success": "New city added successfully!"}
    ALL_CITIES_RETRIEVE_SUCCESS = {"success": "All cities retrieved successfully!"}
    CITY_INFO_RETRIEVE_SUCCESS = {"success": "City information retrieved successfully!"}
    CITIES_FOR_PROVINCE_RETRIEVE_SUCCESS = {
        "success": "Cities for province retrieved successfully!"
    }
    CITY_INFO_UPDATE_SUCCESS = {"success": "City information updated successfully!"}

    COUNTRY_ADD_SUCCESS = {"success": "New country added successfully!"}
    ALL_COUNTRIES_RETRIEVE_SUCCESS = {
        "success": "All countries retrieved successfully!"
    }
    COUNTRY_INFO_RETRIEVE_SUCCESS = {
        "success": "Country information retrieved successfully!"
    }
    COUNTRY_INFO_UPDATE_SUCCESS = {
        "success": "Country information updated successfully!"
    }

    GENDER_ADD_SUCCESS = {"success": "New gender added successfully!"}
    ALL_GENDERS_RETRIEVE_SUCCESS = {"success": "All genders retrieved successfully!"}
    GENDER_INFO_RETRIEVE_SUCCESS = {
        "success": "Gender information retrieved successfully!"
    }
    GENDER_INFO_UPDATE_SUCCESS = {"success": "Gender information updated successfully!"}
    GENDER_INFO_DELETE_SUCCESS = {"success": "Gender information deleted successfully!"}

    IDTYPE_ADD_SUCCESS = {"success": "New ID Type added successfully!"}
    ALL_IDTYPES_RETRIEVE_SUCCESS = {"success": "All ID Types retrieved successfully!"}
    IDTYPE_INFO_RETRIEVE_SUCCESS = {
        "success": "ID Type information retrieved successfully!"
    }
    IDTYPE_INFO_UPDATE_SUCCESS = {"success": "ID Type information updated successfully!"}
    IDTYPE_INFO_DELETE_SUCCESS = {"success": "ID Type information deleted successfully!"}

    ALL_ADDRESS_TYPES_RETRIEVE_SUCCESS = {"success": "All address types retrieved successfully!"}
    ALL_NATIONALITY_TYPES_RETRIEVE_SUCCESS = {"success": "All nationality types retrieved successfully!"}
    ALL_QUALIFICATION_TYPES_RETRIEVE_SUCCESS = {"success": "All qualification types retrieved successfully!"}
    ALL_DOCUMENT_TYPES_RETRIEVE_SUCCESS = {"success": "All document types retrieved successfully!"}

    DESIGNATION_ADD_SUCCESS = {"success": "New designation added successfully!"}
    ALL_DESIGNATIONS_RETRIEVE_SUCCESS = {"success": "All designations retrieved successfully!"}
    DESIGNATION_INFO_UPDATE_SUCCESS = {"success": "Designation information updated successfully!"}
    DESIGNATION_INFO_DELETE_SUCCESS = {"success": "Designation information deleted successfully!"}

    EDUCATION_ADD_SUCCESS = {"success": "New higher education added successfully!"}
    ALL_EDUCATION_RETRIEVE_SUCCESS = {"success": "All higher educations retrieved successfully!"}
    EDUCATION_INFO_UPDATE_SUCCESS = {"success": "higher education information updated successfully!"}
    EDUCATION_INFO_DELETE_SUCCESS = {"success": "higher education information deleted successfully!"}
    
    MODE_ADD_SUCCESS = {"success": "New mode added successfully!"}
    MODE_RETRIEVE_SUCCESS = {"success": "All modes retrieved successfully!"}
    MODE_INFO_UPDATE_SUCCESS = {"success": "mode information updated successfully!"}
    MODE_INFO_DELETE_SUCCESS = {"success": "mode information deleted successfully!"}
    
    #crm field list
    ALL_FIELDS_RETRIEVE_SUCCESS = {
        "success": "All fields retrieved successfully!"
    }
    ALL_SAVED_FILTERS_RETRIEVE_SUCCESS = {
        "success": "All saved filters retrieved successfully!"
    }
    ALL_OPERATIONS_RETRIEVE_SUCCESS = {
        "success": "All operations retrieved successfully!"
    }
    ALL_COMPERSIONS_RETRIEVE_SUCCESS = {
        "success": "All compersions retrieved successfully!"
    }
    ALL_CONDITIONS_RETRIEVE_SUCCESS = {
        "success": "All conditions retrieved successfully!"
    }
    ALL_LIST_ITEM_RETRIEVE_SUCCESS = {
        "success": "All list item retrieved successfully!"
    }
    LIST_ITEM_RETRIVED_SUCCESS = {
        "success" : "list item retrieved successfully!"
    }
    
    EMPLOYMENT_ADD_SUCCESS = {"success": "New employment added successfully!"}
    EMPLOYMENT_INFO_UPDATE_SUCCESS = {"success": "employment information updated successfully!"}
    EMPLOYMENT_DELETE_SUCCESS = {"success": "employment deleted successfully!"}

    GRADE_ADD_SUCCESS = {"success": "New grade added successfully!"}
    ALL_GRADES_RETRIEVE_SUCCESS = {"success": "All grades retrieved successfully!"}
    GRADE_INFO_RETRIEVE_SUCCESS = {
        "success": "Grade information retrieved successfully!"
    }
    GRADE_INFO_UPDATE_SUCCESS = {"success": "Grade information updated successfully!"}
    GRADE_DELETE_SUCCESS = {"success": "Grade deleted successfully!"}

    AUTHOR_ADD_SUCCESS = {"success": "New author added successfully!"}
    ALL_AUTHORS_RETRIEVE_SUCCESS = {"success": "All authors retrieved successfully!"}
    AUTHOR_INFO_RETRIEVE_SUCCESS = {
        "success": "Author information retrieved successfully!"
    }
    AUTHOR_INFO_UPDATE_SUCCESS = {"success": "Author information updated successfully!"}
    AUTHOR_DELETE_SUCCESS = {"success": "Author deleted successfully!"}

    AUTHOR_TYPE_ADD_SUCCESS = {"success": "New author type added successfully!"}
    ALL_AUTHOR_TYPES_RETRIEVE_SUCCESS = {"success": "All author type retrieved successfully!"}
    AUTHOR_TYPE_INFO_RETRIEVE_SUCCESS = {
        "success": "Author type information retrieved successfully!"
    }
    AUTHOR_TYPE_INFO_UPDATE_SUCCESS = {"success": "Author type information updated successfully!"}
    AUTHOR_TYPE_DELETE_SUCCESS = {"success": "Author type deleted successfully!"}

    CHAPTER_ADD_SUCCESS = {"success": "New chapter/module/unit added successfully!"}
    ALL_CHAPTERS_RETRIEVE_SUCCESS = {"success": "All chapters/modules/units retrieved successfully!"}
    CHAPTER_INFO_RETRIEVE_SUCCESS = {
        "success": "Chapter/Module/Unit information retrieved successfully!"
    }
    CHAPTER_INFO_UPDATE_SUCCESS = {"success": "Chapter/Module/Unit information updated successfully!"}
    CHAPTER_DELETE_SUCCESS = {"success": "Chapter/Module/Unit deleted successfully!"}

    SOURCE_ADD_SUCCESS = {"success": "New source added successfully!"}
    ALL_SOURCES_RETRIEVE_SUCCESS = {"success": "All sources retrieved successfully!"}
    SOURCE_INFO_RETRIEVE_SUCCESS = {
        "success": "Source information retrieved successfully!"
    }
    SOURCE_INFO_UPDATE_SUCCESS = {"success": "Source information updated successfully!"}
    SOURCE_DELETE_SUCCESS = {"success": "Source deleted successfully!"}

    DIFFICULTY_ADD_SUCCESS = {"success": "New difficulty added successfully!"}
    ALL_DIFFICULTIES_RETRIEVE_SUCCESS = {"success": "All difficulties retrieved successfully!"}
    DIFFICULTY_INFO_RETRIEVE_SUCCESS = {
        "success": "Difficulty information retrieved successfully!"
    }
    DIFFICULTY_INFO_UPDATE_SUCCESS = {"success": "Difficulty information updated successfully!"}
    DIFFICULTY_DELETE_SUCCESS = {"success": "Difficulty deleted successfully!"}

    SUBJECT_ADD_SUCCESS = {"success": "New subject added successfully!"}
    ALL_SUBJECTS_RETRIEVE_SUCCESS = {"success": "All subjects retrieved successfully!"}
    SUBJECT_INFO_RETRIEVE_SUCCESS = {
        "success": "Subject information retrieved successfully!"
    }
    SUBJECT_INFO_UPDATE_SUCCESS = {"success": "Subject information updated successfully!"}
    SUBJECT_DELETE_SUCCESS = {"success": "Subject deleted successfully!"}

    LANGUAGE_ADD_SUCCESS = {"success": "New language added successfully!"}
    ALL_LANGUAGES_RETRIEVE_SUCCESS = {"success": "All languages retrieved successfully!"}
    LANGUAGE_INFO_RETRIEVE_SUCCESS = {
        "success": "Language information retrieved successfully!"
    }
    LANGUAGE_INFO_UPDATE_SUCCESS = {"success": "Language information updated successfully!"}
    LANGUAGE_DELETE_SUCCESS = {"success": "Language deleted successfully!"}

    PRIVILEGE_ADD_SUCCESS = {"success": "New privilege added successfully!"}
    ALL_PRIVILEGES_RETRIEVE_SUCCESS = {"success": "All privileges retrieved successfully!"}
    PRIVILEGE_INFO_RETRIEVE_SUCCESS = {
        "success": "Privilege information retrieved successfully!"
    }
    PRIVILEGE_INFO_UPDATE_SUCCESS = {"success": "Privilege information updated successfully!"}
    PRIVILEGE_DELETE_SUCCESS = {"success": "Privilege deleted successfully!"}

    TERM_ADD_SUCCESS = {"success": "New term/semester added successfully!"}
    ALL_TERMS_RETRIEVE_SUCCESS = {"success": "All terms/semesters retrieved successfully!"}
    TERM_INFO_RETRIEVE_SUCCESS = {
        "success": "Term/Semester information retrieved successfully!"
    }
    TERM_INFO_UPDATE_SUCCESS = {"success": "Term/Semester information updated successfully!"}
    TERM_DELETE_SUCCESS = {"success": "Term/Semester deleted successfully!"}

    YEAR_ADD_SUCCESS = {"success": "New year added successfully!"}
    ALL_YEARS_RETRIEVE_SUCCESS = {"success": "All years retrieved successfully!"}
    YEAR_INFO_RETRIEVE_SUCCESS = {
        "success": "Year information retrieved successfully!"
    }
    YEAR_INFO_UPDATE_SUCCESS = {"success": "Year information updated successfully!"}
    YEAR_DELETE_SUCCESS = {"success": "Year deleted successfully!"}

    NODE_GROUP_ADD_SUCCESS = {"success": "New group added successfully!"}
    ALL_NODE_GROUPS_RETRIEVE_SUCCESS = {
        "success": "All groups retrieved successfully!"
    }
    NODE_GROUP_INFO_RETRIEVE_SUCCESS = {
        "success": "Group information retrieved successfully!"
    }
    NODE_GROUP_INFO_UPDATE_SUCCESS = {
        "success": "Group information updated successfully!"
    }
    NODE_GROUP_DELETE_SUCCESS = {"success": "Group deleted successfully!"}

    PROVINCE_ADD_SUCCESS = {"success": "New province added successfully!"}
    ALL_PROVINCES_RETRIEVE_SUCCESS = {
        "success": "All provinces retrieved successfully!"
    }
    PROVINCES_FOR_COUNTRY_RETRIEVE_SUCCESS = {
        "success": "Provinces for country retrieved successfully!"
    }
    PROVINCE_INFO_RETRIEVE_SUCCESS = {
        "success": "Province information retrieved successfully!"
    }
    PROVINCE_INFO_UPDATE_SUCCESS = {
        "success": "Province information updated successfully!"
    }

    REPORT_TITLE_ADD_SUCCESS = {"success": "New report title added successfully!"}
    REPORT_TITLE_RETRIEVE_SUCCCESS = {
        "success": "All report title retrieved successfully!"
    }
    REPORT_TITLE_UPDATE_SUCCESS = {
        "success": "Report Title information updated successfully!"
    }
    REPORT_TITLE_DELETE_SUCCESS = {
        "success": "Report Title information deleted successfully!"
    }

    REPORT_SUBJECT_ADD_SUCCESS = {"success": "New report Subject added successfully!"}
    REPORT_SUBJECT_RETRIEVE_SUCCCESS = {
        "success": "All report Subject retrieved successfully!"
    }
    REPORT_SUBJECT_UPDATE_SUCCESS = {
        "success": "Report Subject information updated successfully!"
    }
    ITEM_UPDATE_SUCCESS = {
        "success": "item updated successfully!"
    }
    FORM_UPDATE_SUCCESS = {
        "success": "Form updated successfully!"
    }
    REPORT_SUBJECT_DELETE_SUCCESS = {
        "success": "Report Subject information deleted successfully!"
    }
    ITEM_DELETE_SUCCESS = {
        "success": " item deleted successfully!"
    }
    STATUS_ADD_SUCCESS = {"success": "New status added successfully!"}
    ALL_STATUSES_RETRIEVE_SUCCESS = {"success": "All statuses retrieved successfully!"}
    STATUSES_FOR_STATUS_TYPE_RETRIEVE_SUCCESS = {
        "success": "Statuses for status type retrieved successfully!"
    }
    STATUS_INFO_RETRIEVE_SUCCESS = {
        "success": "Status information retrieved successfully!"
    }
    STATUS_INFO_UPDATE_SUCCESS = {"success": "Status information updated successfully!"}

    STATUS_TYPE_ADD_SUCCESS = {"success": "New status type added successfully!"}
    ALL_STATUS_TYPES_RETRIEVE_SUCCESS = {
        "success": "All status types retrieved successfully!"
    }
    STATUS_TYPE_INFO_RETRIEVE_SUCCESS = {
        "success": "Status type information retrieved successfully!"
    }
    STATUS_TYPE_INFO_UPDATE_SUCCESS = {
        "success": "Status type information updated successfully!"
    }

    STUDENT_ADDRESS_TYPE_ADD_SUCCESS = {
        "success": "New student address type added successfully!"
    }
    ALL_ACTIVE_STUDENT_ADDRESS_TYPES_RETRIEVE_SUCCESS = {
        "success": "All active student address types retrieved successfully!"
    }
    ALL_STUDENT_ADDRESS_TYPES_RETRIEVE_SUCCESS = {
        "success": "All student address types retrieved successfully!"
    }
    STUDENT_ADDRESS_TYPE_INFO_RETRIEVE_SUCCESS = {
        "success": "Student address type information retrieved successfully!"
    }
    STUDENT_ADDRESS_TYPE_INFO_UPDATE_SUCCESS = {
        "success": "Student address type information updated successfully!"
    }
    STUDENT_ADDRESS_TYPE_DELETE_SUCCESS = {
        "success": "Student address type deleted successfully!"
    }
    STUDENT_ADDRESS_TYPE_DISPLAY_ORDER_ADD_SUCCESS = {
        "success": "Student address type display order saved successfully!"
    }

    TITLE_ADD_SUCCESS = {"success": "New title added successfully!"}
    ALL_TITLES_RETRIEVE_SUCCESS = {"success": "All titles retrieved successfully!"}
    TITLE_INFO_RETRIEVE_SUCCESS = {
        "success": "Title information retrieved successfully!"
    }
    TITLE_INFO_UPDATE_SUCCESS = {"success": "Title information updated successfully!"}
    TITLE_INFO_DELETE_SUCCESS = {"success": "Title information deleted successfully!"}

    CAL_EVENT_TYPE_ADD_SUCCESS = {
        "success": "New calendar event type added successfully!"
    }
    ALL_CAL_EVENT_TYPE_RETRIEVE_SUCCESS = {
        "success": "All calendar event type retrieved successfully!"
    }
    CAL_EVENT_TYPE_INFO_RETRIEVE_SUCCESS = {
        "success": "Calendar event type information retrieved successfully!"
    }
    CAL_EVENT_TYPE_INFO_UPDATE_SUCCESS = {
        "success": "Calendar event type information updated successfully!"
    }
    CAL_EVENT_TYPE_INFO_DELETE_SUCCESS = {
        "success": "Calendar event type information deleted successfully!"
    }

    PAYMENT_METHOD_ADD_SUCCESS = {"success": "New payment method added successfully!"}
    ALL_PAYMENT_METHOD_RETRIEVE_SUCCESS = {
        "success": "All payment method retrieved successfully!"
    }
    PAYMENT_METHOD_INFO_RETRIEVE_SUCCESS = {
        "success": "Payment method information retrieved successfully!"
    }
    PAYMENT_METHOD_INFO_UPDATE_SUCCESS = {
        "success": "Payment method information updated successfully!"
    }
    PAYMENT_METHOD_INFO_DELETE_SUCCESS = {
        "success": "Payment method information deleted successfully!"
    }

    ANNOUNCEMENT_TOPIC_ADD_SUCCESS = {
        "success": "New announcement topic added successfully!"
    }
    ALL_ANNOUNCEMENT_TOPIC_RETRIEVE_SUCCESS = {
        "success": "All announcement topic retrieved successfully!"
    }
    ANNOUNCEMENT_TOPIC_INFO_RETRIEVE_SUCCESS = {
        "success": "Announcement topic information retrieved successfully!"
    }
    ANNOUNCEMENT_TOPIC_INFO_UPDATE_SUCCESS = {
        "success": "Announcement topic information updated successfully!"
    }
    ANNOUNCEMENT_TOPIC_INFO_DELETE_SUCCESS = {
        "success": "Announcement topic information deleted successfully!"
    }

    REQUEST_EXPIRATION_ENTRY_ADD_SUCCESS = {
        "success": "New request expiration entry added successfully!"
    }
    ALL_REQUEST_EXPIRATION_ENTRIES_RETRIEVE_SUCCESS = {
        "success": "All request expiration entries retrieved successfully!"
    }
    REQUEST_EXPIRATION_ENTRY_UPDATE_SUCCESS = {
        "success": "Request expiration entry updated successfully!"
    }
    ALL_CRM_USERS_RETRIEVE_SUCCESS = {
        "success": "All crm users retrieved successfully!"
    }

    NODE_GROUP_HIERARCHY_ADD_SUCCESS = {"success": "New group structure added successfully!"}
    ALL_NODE_GROUP_HIERARCHY_RETRIEVE_SUCCESS = {"success": "All group structures retrieved successfully!"}
    NODE_GROUP_HIERARCHY_INFO_RETRIEVE_SUCCESS = {"success": "Group structure information retrieved successfully!"}
    NODE_GROUP_HIERARCHY_INFO_UPDATE_SUCCESS = {"success": "Group structure information updated successfully!"}
    NODE_GROUP_HIERARCHY_DELETE_SUCCESS = {"success": "Group structure deleted successfully!"}
    
    NODE_INFO_UPDATE_SUCCESS = {"success": "Node information updated successfully!"}

    # subscription schema
    CREDIT_ADD_SUCCESS = {"success": "New credit added successfully!"}
    ALL_CREDITS_UNDER_NODE_RETRIEVE_SUCCESS = {
        "success": "All credits under node retrieved successfully!"
    }
    ALL_PAPER_ENROLLMENT_CREDITS_RETRIEVE_SUCCESS = {
        "success": "All credits for paper enrollment retrieved successfully!"
    }
    ALL_PARENT_PAPER_ENROLLMENT_CREDITS_RETRIEVE_SUCCESS = {
        "success": "All credits for parent paper enrollment retrieved successfully!"
    }
    ALL_CREDITS_UNDER_NODE_BY_USER_RETRIEVE_SUCCESS = {
        "success": "All credits by user under node retrieved successfully!"
    }
    SUBSCRIBED_STUDENTS_FOR_PARENT_RETRIEVE_SUCCESS = {
        "success": "Subscribed students for parent retrieved successfully!"
    }

    LEVEL_GRADE_ADD_SUCCESS = {"success": "New level grade added successfully!"}
    ALL_LEVEL_GRADES_UNDER_NODE_RETRIEVE_SUCCESS = {
        "success": "All level grades under node retrieved successfully!"
    }
    LEVEL_GRADE_UPDATE_SUCCESS = {"success": "Level grade updated successfully!"}
    LEVEL_GRADE_DELETE_SUCCESS = {"success": "Level grade deleted successfully!"}

    CHECKOUT_SEESION_CREATE_SUCCESS = {
        "success": "Checkout session created successfully!"
    }
    RETRIEVE_ORDER_SUCCESS = {"success": "Order retrieved successfully!"}

    CREDIT_PACKAGE_PRICE_ADD_SUCCESS = {"success": "New credit package price added successfully!"}
    CREDIT_PACKAGE_PRICE_DELETE_SUCCESS = {"success": "Credit package price deleted successfully!"}
    CREDIT_PACKAGE_PRICE_UPDATE_SUCCESS = {"success": "Credit package price updated successfully!"}
    ALL_CREDIT_PACKAGE_PRICES_UNDER_NODE_RETRIEVE_SUCCESS = {
        "success": "All credit package prices under node retrieved successfully!"
    }
    ALL_ACTIVE_CREDIT_PACKAGE_PRICES_UNDER_NODE_RETRIEVE_SUCCESS = {
        "success": "All active credit package prices under node retrieved successfully!"
    }
    LEVEL_PRICE_ADD_SUCCESS = {"success": "New level price added successfully!"}
    ALL_ACTIVE_LEVEL_PRICES_UNDER_NODE_RETRIEVE_SUCCESS = {
        "success": "All active level prices under node retrieved successfully!"
    }
    ALL_ACTIVE_LEVEL_PRICES_BY_GRADE_RETRIEVE_SUCCESS = {
        "success": "All active level prices by grade retrieved successfully!"
    }
    ALL_ACTIVE_CREDIT_PACKAGES_RETRIEVE_SUCCESS = {
        "success": "Active credit packages unavailable!"
    }
    ALL_ACTIVE_CREDIT_PACKAGES_RETRIEVED_PRICE_UNAVAILABLE = {
        "success": "Credit packages are unavailable due to missing credit unit prices!"
    }
    ALL_ACTIVE_CREDIT_PACKAGES_RETRIEVE_SUCCESS = {
        "success": "All active credit packages retrieved successfully!"
    }
    ALL_LEVEL_PRICES_UNDER_NODE_RETRIEVE_SUCCESS = {
        "success": "All level prices under node retrieved successfully!"
    }
    LEVEL_PRICE_UPDATE_SUCCESS = {"success": "Level price updated successfully!"}
    LEVEL_PRICE_DELETE_SUCCESS = {"success": "Level price deleted successfully!"}

    LEVEL_ADD_SUCCESS = {"success": "New level added successfully!"}
    ALL_LEVELS_UNDER_NODE_RETRIEVE_SUCCESS = {
        "success": "All levels under node retrieved successfully!"
    }
    LEVEL_UPDATE_SUCCESS = {"success": "Level updated successfully!"}
    LEVEL_DELETE_SUCCESS = {"success": "Level deleted successfully!"}

    TYPE_ADD_SUCCESS = {"success": "New type added successfully!"}
    ALL_TYPES_UNDER_NODE_RETRIEVE_SUCCESS = {
        "success": "All types under node retrieved successfully!"
    }
    ALL_ACTIVE_TYPES_UNDER_NODE_RETRIEVE_SUCCESS = {
        "success": "All active types under node retrieved successfully!"
    }
    TYPE_UPDATE_SUCCESS = {"success": "Type updated successfully!"}
    TYPE_DELETE_SUCCESS = {"success": "Type deleted successfully!"}


    CREDIT_PACKAGE_ADD_SUCCESS = {"success": "New credit package added successfully!"}
    ALL_CREDIT_PACKAGES_UNDER_NODE_RETRIEVE_SUCCESS = {
        "success": "All credit packages under node retrieved successfully!"
    }
    ALL_ACTIVE_CREDIT_PACKAGES_UNDER_NODE_RETRIEVE_SUCCESS = {
        "success": "All active credit packages under node retrieved successfully!"
    }
    CREDIT_PACKAGE_UPDATE_SUCCESS = {"success": "Credit package updated successfully!"}
    CREDIT_PACKAGE_DELETE_SUCCESS = {"success": "Credit package deleted successfully!"}

    MANUAL_PAYMENT_SUCCESS = {"success": "Manual payment done successfully!"}
    ALL_TRANSACTIONS_UNDER_NODE_RETRIEVE_SUCCESS = {
        "success": "All transactions under node retrieved successfully!"
    }
    ALL__TRANSACTIONS_UNDER_NODE_BY_USER_RETRIEVE_SUCCESS = {
        "success": "All transactions by user under node retrieved successfully!"
    }

    CREDIT_CATEGORY_CREATE_SUCCESS = {"success": "New credit category added successfully!"}
    ALL_CREDIT_CATEGORIES_RETRIEVE_SUCCESS = {"success": "All credit categories retrieved successfully!"}
    CREDIT_CATEGORY_RETRIEVE_SUCCESS = {"success": "Credit category retrieved successfully!"}
    CREDIT_CATEGORY_UPDATE_SUCCESS = {"success": "Credit category updated successfully!"}
    CREDIT_CATEGORY_DELETE_SUCCESS = {"success": "Credit category deleted successfully!"}

    PURCHASE_METHOD_CREATE_SUCCESS = {"success": "New purchase method added successfully!"}
    ALL_PURCHASE_METHODS_RETRIEVE_SUCCESS = {"success": "All purchase methods retrieved successfully!"}
    PURCHASE_METHOD_RETRIEVE_SUCCESS = {"success": "Purchase method retrieved successfully!"}
    PURCHASE_METHOD_UPDATE_SUCCESS = {"success": "Purchase method updated successfully!"}
    PURCHASE_METHOD_DELETE_SUCCESS = {"success": "Purchase method deleted successfully!"}

    CREDIT_PRICE_CREATE_SUCCESS = {"success": "New one credit price added successfully!"}
    ALL_CREDIT_PRICES_RETRIEVE_SUCCESS = {"success": "All one credit prices retrieved successfully!"}
    CREDIT_PRICE_RETRIEVE_SUCCESS = {"success": "One credit price retrieved successfully!"}
    CREDIT_PRICE_UPDATE_SUCCESS = {"success": "One credit price updated successfully!"}
    CREDIT_PRICE_DELETE_SUCCESS = {"success": "One credit price deleted successfully!"}

    CURRENCY_TYPE_CREATE_SUCCESS = {"success": "New currency type added successfully!"}
    ALL_CURRENCY_TYPES_RETRIEVE_SUCCESS = {"success": "All currency types retrieved successfully!"}
    CURRENCY_TYPE_UPDATE_SUCCESS = {"success": "Currency type updated successfully!"}
    CURRENCY_TYPE_DELETE_SUCCESS = {"success": "Currency type deleted successfully!"}

    CREDIT_CATEGORY_STATUS_CREATE_SUCCESS = {"success": "Credit category status created successfully!"}
    CREDIT_CATEGORY_STATUS_RETRIEVE_SUCCESS = {"success": "Credit category statuses retrieved successfully!"}
    CREDIT_CATEGORY_STATUS_UPDATE_SUCCESS = {"success": "Credit category status updated successfully!"}
    CREDIT_CATEGORY_STATUS_DELETE_SUCCESS = {"success": "Credit category deleted successfully!"}

    APP_CONFIG_CREATE_SUCCESS = {"success": "App config created successfully!"}
    APP_CONFIG_RETRIEVE_SUCCESS = {"success": "App config retrieved successfully!"}
    APP_CONFIG_UPDATE_SUCCESS = {"success": "App config updated successfully!"}
    APP_CONFIG_DELETE_SUCCESS = {"success": "App config deleted successfully!"}
    
    TEMPLATE_CREATE_SUCCESS = {
        "success": "Template successfully!"
    }
    TEMPLATE_NOT_AVAILABLE = {
        "success": "Template not available!"
    }
    SECTION_CREATE_SUCCESS = {
        "success": "Template successfully!"
    }

    PART_CREATE_SUCCESS = {
        "success": "Part created successfully!"
    }
    
    #config schema
    TENANT_ADD_SUCCESS = {"success": "New tenant added successfully!"}
    ALL_TENANTS_RETRIEVE_SUCCESS = {"success": "All tenants retrieved successfully!"}
    TENANT_INFO_RETRIEVE_SUCCESS = {"success": "Tenant information retrieved successfully!"}
    TENANT_INFO_UPDATE_SUCCESS = {"success": "Tenant information updated successfully!"}
    TENANT_DELETE_SUCCESS = {"success": "Tenant deleted successfully!"}

    GLOBAL_PARAMETER_ADD_SUCCESS = {"success": "New global parameter added successfully!"}
    ALL_GLOBAL_PARAMETERS_RETRIEVE_SUCCESS = {"success": "All global parameters retrieved successfully!"}
    GLOBAL_PARAMETER_INFO_RETRIEVE_SUCCESS = {"success": "Global parameter information retrieved successfully!"}
    GLOBAL_PARAMETER_INFO_UPDATE_SUCCESS = {"success": "Global parameter information updated successfully!"}
    GLOBAL_PARAMETER_DELETE_SUCCESS = {"success": "Global parameter deleted successfully!"}

    TENANT_PARAMETER_ADD_SUCCESS = {"success": "New tenant parameter added successfully!"}
    ALL_TENANT_PARAMETERS_RETRIEVE_SUCCESS = {"success": "All tenant parameters retrieved successfully!"}
    TENANT_PARAMETER_INFO_RETRIEVE_SUCCESS = {"success": "Tenant paramter information retrieved successfully!"}
    TENANT_PARAMETER_INFO_UPDATE_SUCCESS = {"success": "Tenant paramter information updated successfully!"}
    TENANT_PARAMETER_DELETE_SUCCESS = {"success": "Tenant paramter deleted successfully!"}

    TENANT_LOGO_ADD_SUCCESS = {"success": "New tenant logo added successfully!"}
    ALL_TENANT_LOGOS_RETRIEVE_SUCCESS = {"success": "All tenant logos retrieved successfully!"}
    TENANT_LOGO_INFO_RETRIEVE_SUCCESS = {"success": "Tenant logo information retrieved successfully!"}
    TENANT_LOGO_INFO_UPDATE_SUCCESS = {"success": "Tenant logo information updated successfully!"}
    TENANT_LOGO_DELETE_SUCCESS = {"success": "Tenant logo deleted successfully!"}

    #acdemic schema
    INSTITUTION_ADD_SUCCESS = {"success": "Institution added successfully!"}
    ALL_INSTITUTIONS_RETRIEVE_SUCCESS = {"success": "All institutions retrieved successfully!"}
    INSTITUTION_UPDATE_SUCCESS = {"success": "Institution updated successfully!"}
    INSTITUTION_DELETE_SUCCESS = {"success": "Institution deleted successfully!"}

    FACULTY_ADD_SUCCESS = {"success": "Faculty added successfully!"}
    ALL_FACULTIES_RETRIEVE_SUCCESS = {"success": "All faculties retrieved successfully!"}
    FACULTY_UPDATE_SUCCESS = {"success": "Faculty updated successfully!"}
    FACULTY_DELETE_SUCCESS = {"success": "Faculty deleted successfully!"}

    DEPARTMENT_ADD_SUCCESS = {"success": "Department added successfully!"}
    ALL_DEPARTMENTS_RETRIEVE_SUCCESS = {"success": "All departments retrieved successfully!"}
    DEPARTMENT_UPDATE_SUCCESS = {"success": "Department updated successfully!"}
    DEPARTMENT_DELETE_SUCCESS = {"success": "Department deleted successfully!"}

    PROGRAM_TYPE_ADD_SUCCESS = {"success": "Program type added successfully!"}
    ALL_PROGRAM_TYPES_RETRIEVE_SUCCESS = {"success": "All program types retrieved successfully!"}
    PROGRAM_TYPE_UPDATE_SUCCESS = {"success": "Program type updated successfully!"}
    PROGRAM_TYPE_DELETE_SUCCESS = {"success": "Program type deleted successfully!"}

    LEVEL_TYPE_ADD_SUCCESS = {"success": "Level type added successfully!"}
    ALL_LEVEL_TYPES_RETRIEVE_SUCCESS = {"success": "All level types retrieved successfully!"}
    LEVEL_TYPE_UPDATE_SUCCESS = {"success": "Level type updated successfully!"}
    LEVEL_TYPE_DELETE_SUCCESS = {"success": "Level type deleted successfully!"}

    LEVEL_ADD_SUCCESS = {"success": "Level added successfully!"}
    ALL_LEVELS_RETRIEVE_SUCCESS = {"success": "All levels retrieved successfully!"}
    LEVEL_UPDATE_SUCCESS = {"success": "Level updated successfully!"}
    LEVEL_DELETE_SUCCESS = {"success": "Level deleted successfully!"}

    PROGRAM_ADD_SUCCESS = {"success": "Program added successfully!"}
    ALL_PROGRAMS_RETRIEVE_SUCCESS = {"success": "All programs retrieved successfully!"}
    PROGRAM_UPDATE_SUCCESS = {"success": "Program updated successfully!"}
    PROGRAM_DELETE_SUCCESS = {"success": "Program deleted successfully!"}

    COURSE_ADD_SUCCESS = {"success": "Course added successfully!"}
    ALL_COURSES_RETRIEVE_SUCCESS = {"success": "All courses retrieved successfully!"}
    COURSE_UPDATE_SUCCESS = {"success": "Course updated successfully!"}
    COURSE_DELETE_SUCCESS = {"success": "Course deleted successfully!"}

    BATCH_ADD_SUCCESS = {"success": "Batch added successfully!"}
    ALL_BATCHES_RETRIEVE_SUCCESS = {"success": "All batches retrieved successfully!"}
    BATCH_UPDATE_SUCCESS = {"success": "Batch updated successfully!"}
    BATCH_DELETE_SUCCESS = {"success": "Batch deleted successfully!"}

    SEMESTER_ADD_SUCCESS = {"success": "Semester added successfully!"}
    ALL_SEMESTERS_RETRIEVE_SUCCESS = {"success": "All semesters retrieved successfully!"}
    SEMESTER_UPDATE_SUCCESS = {"success": "Semester updated successfully!"}
    SEMESTER_DELETE_SUCCESS = {"success": "Semester deleted successfully!"}

    MODULE_ADD_SUCCESS = {"success": "Module added successfully!"}
    ALL_MODULES_RETRIEVE_SUCCESS = {"success": "All modules retrieved successfully!"}
    MODULE_UPDATE_SUCCESS = {"success": "Module updated successfully!"}
    MODULE_DELETE_SUCCESS = {"success": "Module deleted successfully!"}

    LESSON_ADD_SUCCESS = {"success": "Lesson added successfully!"}
    ALL_LESSONS_RETRIEVE_SUCCESS = {"success": "All lessons retrieved successfully!"}
    LESSON_UPDATE_SUCCESS = {"success": "Lesson updated successfully!"}
    LESSON_DELETE_SUCCESS = {"success": "Lesson deleted successfully!"}

    REQUIREMENT_TYPE_ADD_SUCCESS = {"success": "Requirement type added successfully!"}
    ALL_REQUIREMENT_TYPES_RETRIEVE_SUCCESS = {"success": "All requirement types retrieved successfully!"}
    REQUIREMENT_TYPE_UPDATE_SUCCESS = {"success": "Requirement type updated successfully!"}
    REQUIREMENT_TYPE_DELETE_SUCCESS = {"success": "Requirement type deleted successfully!"}

    REQUIREMENT_ADD_SUCCESS = {"success": "Requirement added successfully!"}
    ALL_REQUIREMENTS_RETRIEVE_SUCCESS = {"success": "All requirements retrieved successfully!"}
    REQUIREMENT_UPDATE_SUCCESS = {"success": "Requirement updated successfully!"}
    REQUIREMENT_DELETE_SUCCESS = {"success": "Requirement deleted successfully!"}

    PROGRAM_COURSE_ADD_SUCCESS = {"success": "Program-course added successfully!"}
    ALL_PROGRAM_COURSES_RETRIEVE_SUCCESS = {"success": "All program-courses retrieved successfully!"}
    PROGRAM_COURSE_UPDATE_SUCCESS = {"success": "Program-course updated successfully!"}
    PROGRAM_COURSE_DELETE_SUCCESS = {"success": "Program-course deleted successfully!"}

    COURSE_MODULE_ADD_SUCCESS = {"success": "Course-module added successfully!"}
    ALL_COURSE_MODULES_RETRIEVE_SUCCESS = {"success": "All course-modules retrieved successfully!"}
    COURSE_MODULE_UPDATE_SUCCESS = {"success": "Course-module updated successfully!"}
    COURSE_MODULE_DELETE_SUCCESS = {"success": "Course-module deleted successfully!"}

    OFFERED_COURSE_ADD_SUCCESS = {"success": "Offered course added successfully!"}
    ALL_OFFERED_COURSES_RETRIEVE_SUCCESS = {"success": "All offered courses retrieved successfully!"}
    ALL_OPEN_OFFERED_COURSES_RETRIEVE_SUCCESS = {"success": "All offered courses open for enrollment retrieved successfully!"}
    OFFERED_COURSE_UPDATE_SUCCESS = {"success": "Offered course updated successfully!"}
    OFFERED_COURSE_DELETE_SUCCESS = {"success": "Offered course deleted successfully!"}

    ROLE_PERMISSION_ADD_SUCCESS = {"success": "New role permission added successfully!"}
    ROLE_PERMISSION_FETCH_SUCCESS = {"success": "Role permission list retrived successfully!"}

    ROLE_METADATA_FETCH_SUCCESS = {"success": "Role metadata list retrived successfully!"}

    OFFERED_PROGRAM_ADD_SUCCESS = {"success": "Offered program added successfully!"}
    ALL_OFFERED_PROGRAMS_RETRIEVE_SUCCESS = {"success": "All offered programs retrieved successfully!"}
    ALL_OPEN_OFFERED_PROGRAMS_RETRIEVE_SUCCESS = {"success": "All offered programs open for registration retrieved successfully!"}
    OFFERED_PROGRAM_UPDATE_SUCCESS = {"success": "Offered program updated successfully!"}
    OFFERED_PROGRAM_DELETE_SUCCESS = {"success": "Offered program deleted successfully!"}

    PROGRAM_REGISTRATION_SUBMIT_SUCCESS = {"success": "Program registration submitted successfully (Pending approval)!"}
    ALL_PROGRAM_REGISTRATIONS_RETRIEVE_SUCCESS = {"success": "All program registrations retrieved successfully!"}
    MY_REGISTERED_PROGRAMS_RETRIEVE_SUCCESS = {"success": "My registered programs retrieved successfully!"}

    COURSE_ENROLLMENT_SUBMIT_SUCCESS = {"success": "Course enrollment submitted successfully (Pending approval)!"}
    ALL_COURSE_ENROLLMENTS_RETRIEVE_SUCCESS = {"success": "All course enrollments retrieved successfully!"}
    MY_ENROLLED_COURSES_RETRIEVE_SUCCESS = {"success": "My enrolled courses retrieved successfully!"}

    #stu fin schema
    PRICE_CONFIG_ADD_SUCCESS = {"success": "Price config added successfully!"}
    ALL_PRICE_CONFIGS_RETRIEVE_SUCCESS = {"success": "All price configs retrieved successfully!"}
    PRICE_CONFIG_UPDATE_SUCCESS = {"success": "Fee group updated successfully!"}
    PRICE_CONFIG_DELETE_SUCCESS = {"success": "Price config deleted successfully!"}

    INSTALLMENT_TYPE_ADD_SUCCESS = {"success": "Installment type added successfully!"}
    ALL_INSTALLMENT_TYPES_RETRIEVE_SUCCESS = {"success": "All installment types retrieved successfully!"}
    ALL_ACTIVE_INSTALLMENT_TYPES_RETRIEVE_SUCCESS = {"success": "All active installment types retrieved successfully!"}
    INSTALLMENT_TYPE_UPDATE_SUCCESS = {"success": "Installment type updated successfully!"}
    INSTALLMENT_TYPE_DELETE_SUCCESS = {"success": "Installment type deleted successfully!"}

    FEE_TYPE_ADD_SUCCESS = {"success": "Fee type added successfully!"}
    ALL_FEE_TYPES_RETRIEVE_SUCCESS = {"success": "All fee types retrieved successfully!"}
    ALL_ACTIVE_FEE_TYPES_RETRIEVE_SUCCESS = {"success": "All active fee types retrieved successfully!"}
    FEE_TYPE_UPDATE_SUCCESS = {"success": "Fee type updated successfully!"}
    FEE_TYPE_DELETE_SUCCESS = {"success": "Fee type deleted successfully!"}

    PAYMENT_PLAN_ADD_SUCCESS = {"success": "Payment plan added successfully!"}
    ALL_PAYMENT_PLANS_RETRIEVE_SUCCESS = {"success": "All payment plans retrieved successfully!"}
    PAYMENT_PLAN_UPDATE_SUCCESS = {"success": "Payment plan updated successfully!"}
    PAYMENT_PLAN_DELETE_SUCCESS = {"success": "Payment plan deleted successfully!"}

    PRICE_ADD_SUCCESS = {"success": "Price added successfully!"}
    ALL_PRICES_RETRIEVE_SUCCESS = {"success": "All prices retrieved successfully!"}
    PRICE_UPDATE_SUCCESS = {"success": "Price updated successfully!"}
    PRICE_DELETE_SUCCESS = {"success": "Price deleted successfully!"}

    PAYMENT_PLAN_PRICE_ADD_SUCCESS = {"success": "Payment plan price added successfully!"}
    ALL_PAYMENT_PLAN_PRICES_RETRIEVE_SUCCESS = {"success": "All payment plan prices retrieved successfully!"}
    PAYMENT_PLAN_PRICE_UPDATE_SUCCESS = {"success": "Payment plan price updated successfully!"}
    PAYMENT_PLAN_PRICE_DELETE_SUCCESS = {"success": "Payment plan price deleted successfully!"}

    PAYMENT_PRICE_PLAN_ADD_SUCCESS = {"success": "Payment price plan added successfully!"}
    PAYMENT_PRICE_PLANS_BULK_ADD_SUCCESS = {"success": "Payment price plans added as bulk successfully!"}
    ALL_PAYMENT_PRICE_PLANS_RETRIEVE_SUCCESS = {"success": "All payment price plans retrieved successfully!"}
    PAYMENT_PRICE_PLAN_UPDATE_SUCCESS = {"success": "Payment price plan updated successfully!"}
    PAYMENT_PRICE_PLAN_DELETE_SUCCESS = {"success": "Payment price plan deleted successfully!"}

    # status codes
    STATUS_CODE_200 = 200
    STATUS_CODE_201 = 201
    STATUS_CODE_204 = 204


class FederationService:
    MICROSOFT = "MicrosoftLogin"
    GOOGLE = "GoogleLogin"
    FACEBOOK = "FacebookLogin"
