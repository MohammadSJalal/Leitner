document.addEventListener('DOMContentLoaded', () => {
    new Form_utils.AuthFormBase({
        formId: 'signupForm',
        validators: {
            full_name: Form_utils.validateFullName,
            email: Form_utils.validateEmail,
            username: Form_utils.validateUsername,
            password: Form_utils.validatePassword,
            password2: Form_utils.validatePasswordConfirm,
        },
    });
});
