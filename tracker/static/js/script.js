/**
 * Subscription Tracker - JavaScript Utilities
 * Main JavaScript file for frontend functionality
 */

// ========================================
// Document Ready
// ========================================

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    initializeTooltips();
    
    // Initialize popovers
    initializePopovers();
    
    // Initialize alerts auto-dismiss
    initializeAutoCloseAlerts();
    
    // Initialize confirmation dialogs
    initializeConfirmationDialogs();
    
    // Initialize dark mode toggle (if available)
    initializeDarkMode();
    
    console.log('Subscription Tracker initialized');
});

// ========================================
// Tooltips
// ========================================

function initializeTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

// ========================================
// Popovers
// ========================================

function initializePopovers() {
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
}

// ========================================
// Auto-close Alerts
// ========================================

function initializeAutoCloseAlerts() {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        // Auto-close success alerts after 5 seconds
        if (alert.classList.contains('alert-success')) {
            setTimeout(function() {
                const bsAlert = new bootstrap.Alert(alert);
                bsAlert.close();
            }, 5000);
        }
    });
}

// ========================================
// Confirmation Dialogs
// ========================================

function initializeConfirmationDialogs() {
    const deleteButtons = document.querySelectorAll('.btn-delete, a[href*="/delete/"]');
    deleteButtons.forEach(function(button) {
        button.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to delete this item? This action cannot be undone.')) {
                e.preventDefault();
            }
        });
    });
}

// ========================================
// Dark Mode Toggle
// ========================================

function initializeDarkMode() {
    const darkModeToggle = document.getElementById('dark-mode-toggle');
    const isDarkMode = document.body.classList.contains('dark-mode');

    if (isDarkMode) {
        enableDarkMode();
    } else {
        disableDarkMode();
    }

    if (darkModeToggle) {
        darkModeToggle.checked = isDarkMode;

        darkModeToggle.addEventListener('change', function() {
            if (this.checked) {
                enableDarkMode();
            } else {
                disableDarkMode();
            }
        });
    }
}

function enableDarkMode() {
    document.documentElement.setAttribute('data-bs-theme', 'dark');
    document.body.classList.add('dark-mode');
}

function disableDarkMode() {
    document.documentElement.removeAttribute('data-bs-theme');
    document.body.classList.remove('dark-mode');
}

// ========================================
// Utility Functions
// ========================================

/**
 * Format currency value
 */
function formatCurrency(value) {
    return new Intl.NumberFormat('en-IN', {
        style: 'currency',
        currency: 'INR',
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    }).format(value);
}

/**
 * Format date
 */
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'long', day: 'numeric' };
    return new Date(dateString).toLocaleDateString('en-US', options);
}

/**
 * Show loading spinner
 */
function showLoadingSpinner(element) {
    const spinner = document.createElement('div');
    spinner.className = 'spinner-border spinner-border-sm me-2';
    spinner.setAttribute('role', 'status');
    spinner.innerHTML = '<span class="visually-hidden">Loading...</span>';
    element.innerHTML = '';
    element.appendChild(spinner);
}

/**
 * Hide loading spinner
 */
function hideLoadingSpinner(element) {
    const spinner = element.querySelector('.spinner-border');
    if (spinner) {
        spinner.remove();
    }
}

/**
 * Show toast notification
 */
function showToast(message, type = 'info') {
    const toastHTML = `
        <div class="toast align-items-center text-white bg-${type}" role="alert" aria-live="assertive" aria-atomic="true">
            <div class="d-flex">
                <div class="toast-body">
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Close"></button>
            </div>
        </div>
    `;
    
    const container = document.getElementById('toast-container');
    if (container) {
        container.insertAdjacentHTML('beforeend', toastHTML);
    }
}

/**
 * Validate form before submission
 */
function validateForm(formId) {
    const form = document.getElementById(formId);
    if (!form) return true;

    const inputs = form.querySelectorAll('input[required], select[required], textarea[required]');
    let isValid = true;

    inputs.forEach(function(input) {
        if (!input.value.trim()) {
            input.classList.add('is-invalid');
            isValid = false;
        } else {
            input.classList.remove('is-invalid');
        }
    });

    return isValid;
}

/**
 * Reset form fields
 */
function resetFormFields(formId) {
    const form = document.getElementById(formId);
    if (form) {
        form.reset();
        const inputs = form.querySelectorAll('input, select, textarea');
        inputs.forEach(function(input) {
            input.classList.remove('is-invalid', 'is-valid');
        });
    }
}

/**
 * Calculate days until renewal (for client-side display)
 */
function calculateDaysUntilRenewal(renewalDateString) {
    const renewalDate = new Date(renewalDateString);
    const today = new Date();
    today.setHours(0, 0, 0, 0);
    renewalDate.setHours(0, 0, 0, 0);
    
    const timeDiff = renewalDate - today;
    const daysDiff = Math.ceil(timeDiff / (1000 * 3600 * 24));
    
    return daysDiff;
}

/**
 * Check if subscription is renewing soon
 */
function isRenewingSoon(renewalDateString, days = 7) {
    const daysUntil = calculateDaysUntilRenewal(renewalDateString);
    return daysUntil >= 0 && daysUntil <= days;
}

/**
 * Format number with commas
 */
function formatNumber(num) {
    return num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ',');
}

/**
 * Toggle loading state on button
 */
function toggleButtonLoading(button, isLoading = true) {
    if (isLoading) {
        button.disabled = true;
        button.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Loading...';
    } else {
        button.disabled = false;
        button.innerHTML = button.getAttribute('data-original-text') || 'Submit';
    }
}

// ========================================
// Export Functions (Global)
// ========================================

window.SubscriptionTracker = {
    formatCurrency: formatCurrency,
    formatDate: formatDate,
    showLoadingSpinner: showLoadingSpinner,
    hideLoadingSpinner: hideLoadingSpinner,
    showToast: showToast,
    validateForm: validateForm,
    resetFormFields: resetFormFields,
    calculateDaysUntilRenewal: calculateDaysUntilRenewal,
    isRenewingSoon: isRenewingSoon,
    formatNumber: formatNumber,
    toggleButtonLoading: toggleButtonLoading
};

console.log('Subscription Tracker utilities loaded successfully');
