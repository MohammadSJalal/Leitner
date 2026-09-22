document.addEventListener('DOMContentLoaded', () => {
    new Form_utils.AuthFormBase({
        formId: 'signinForm',
        validators: {
            username: Form_utils.validateUsername,
            password: (value) => Form_utils.validateRequired(value, 'Password is required'),
        },
    });
});
