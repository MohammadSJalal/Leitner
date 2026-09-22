// Shared form validation utilities for Account auth pages.

class Form_utils {
    static validateEmail(value) {
        if (!value) {
            return { isValid: false, message: 'Email address is required' };
        }
        const emailRegex = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
        if (!emailRegex.test(value)) {
            return { isValid: false, message: 'Please enter a valid email address' };
        }
        return { isValid: true };
    }

    static validatePassword(value) {
        if (!value) {
            return { isValid: false, message: 'Password is required' };
        }
        if (value.length < 8) {
            return { isValid: false, message: 'Password must be at least 8 characters long' };
        }
        if (!/(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$!%*?&])/.test(value)) {
            return {
                isValid: false,
                message: 'Use uppercase, lowercase, a number, and a special character (@#$!%*?&)',
            };
        }
        return { isValid: true };
    }

    static validateUsername(value) {
        if (!value) {
            return { isValid: false, message: 'Username is required' };
        }
        if (!/^[a-zA-Z]+[0-9]*$/.test(value)) {
            return {
                isValid: false,
                message: 'Username must start with letters and may end with numbers',
            };
        }
        return { isValid: true };
    }

    static validateFullName(value) {
        if (!value || value.trim().length < 2) {
            return { isValid: false, message: 'Please enter your full name' };
        }
        return { isValid: true };
    }

    static validatePasswordConfirm(value, _field, form) {
        const password = form?.querySelector('#password')?.value || '';
        if (!value) {
            return { isValid: false, message: 'Please confirm your password' };
        }
        if (value !== password) {
            return { isValid: false, message: 'Passwords do not match' };
        }
        return { isValid: true };
    }

    static validateRequired(value, message = 'This field is required') {
        if (!value) {
            return { isValid: false, message };
        }
        return { isValid: true };
    }

    static showError(fieldName, message, formGroupSelector = '.field') {
        const field = document.getElementById(fieldName);
        if (!field) return;

        const formGroup = field.closest(formGroupSelector);
        const errorElement =
            document.getElementById(fieldName + 'Error') ||
            formGroup?.querySelector('.field-error');

        if (formGroup) formGroup.classList.add('error');
        if (errorElement) {
            errorElement.textContent = message;
            errorElement.classList.add('show');
        }

        field.setAttribute('aria-invalid', 'true');
        field.style.animation = 'shake 0.5s ease-in-out';
        field.addEventListener('animationend', () => {
            field.style.animation = '';
        }, { once: true });
    }

    static clearError(fieldName, formGroupSelector = '.field') {
        const field = document.getElementById(fieldName);
        if (!field) return;

        const formGroup = field.closest(formGroupSelector);
        const errorElement =
            document.getElementById(fieldName + 'Error') ||
            formGroup?.querySelector('.field-error');

        if (formGroup) formGroup.classList.remove('error');
        if (errorElement) {
            errorElement.classList.remove('show');
            errorElement.textContent = '';
        }

        field.removeAttribute('aria-invalid');
    }

    static addSharedAnimations() {
        if (document.getElementById('shared-animations')) return;

        const style = document.createElement('style');
        style.id = 'shared-animations';
        style.textContent = `
            @keyframes shake {
                0%, 100% { transform: translateX(0); }
                25% { transform: translateX(-5px); }
                75% { transform: translateX(5px); }
            }

            @media (prefers-reduced-motion: reduce) {
                *, *::before, *::after {
                    animation-duration: 0.01ms !important;
                    animation-iteration-count: 1 !important;
                    transition-duration: 0.01ms !important;
                }
            }
        `;
        document.head.appendChild(style);
    }
}

Form_utils.AuthFormBase = class AuthFormBase {
    constructor(options = {}) {
        this.form = options.form || document.getElementById(options.formId);
        if (!this.form) return;

        this.formGroupSelector = options.formGroupSelector || '.field';
        this.validators = options.validators || {};
        this.isSubmitting = false;

        this.init();
    }

    init() {
        Form_utils.addSharedAnimations();
        this.form.addEventListener('submit', (event) => this.handleSubmit(event));

        Object.keys(this.validators).forEach((name) => {
            const field = document.getElementById(name);
            if (!field) return;

            field.addEventListener('blur', () => this.validateField(name));
            field.addEventListener('input', () => this.clearError(name));
        });
    }

    handleSubmit(event) {
        if (this.isSubmitting) return;

        if (!this.validateForm()) {
            event.preventDefault();
            this.shakeForm();
        }
    }

    validateForm() {
        return Object.keys(this.validators).every((name) => this.validateField(name));
    }

    validateField(name) {
        const field = document.getElementById(name);
        const validator = this.validators[name];
        if (!field || !validator) return true;

        const result = validator(field.value.trim(), field, this.form);
        if (result.isValid) {
            this.clearError(name);
        } else {
            this.showError(name, result.message);
        }
        return result.isValid;
    }

    showError(name, message) {
        Form_utils.showError(name, message, this.formGroupSelector);
    }

    clearError(name) {
        Form_utils.clearError(name, this.formGroupSelector);
    }

    shakeForm() {
        this.form.style.animation = 'shake 0.5s ease-in-out';
        this.form.addEventListener('animationend', () => {
            this.form.style.animation = '';
        }, { once: true });
    }
};
