/**
 * MERITO FRONTEND ENHANCEMENTS
 * Modern JavaScript interactions and utilities
 */

// ===================================
// TOAST NOTIFICATION SYSTEM
// ===================================

class ToastNotification {
  constructor() {
    this.container = this.createContainer();
  }
  
  createContainer() {
    let container = document.getElementById('toast-container');
    if (!container) {
      container = document.createElement('div');
      container.id = 'toast-container';
      document.body.appendChild(container);
    }
    return container;
  }
  
  show(message, type = 'info', duration = 3000) {
    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    
    const icons = {
      success: 'fa-check-circle',
      error: 'fa-exclamation-circle',
      warning: 'fa-exclamation-triangle',
      info: 'fa-info-circle'
    };
    
    toast.innerHTML = `
      <div class="toast-icon">
        <i class="fas ${icons[type]}"></i>
      </div>
      <div class="toast-content">
        <p>${message}</p>
      </div>
      <button class="toast-close" onclick="this.closest('.toast').remove()">
        <i class="fas fa-times"></i>
      </button>
    `;
    
    this.container.appendChild(toast);
    
    if (duration > 0) {
      setTimeout(() => {
        toast.style.opacity = '0';
        toast.style.transform = 'translateX(100%)';
        setTimeout(() => toast.remove(), 300);
      }, duration);
    }
    
    return toast;
  }
  
  success(message, duration) {
    return this.show(message, 'success', duration);
  }
  
  error(message, duration) {
    return this.show(message, 'error', duration);
  }
  
  warning(message, duration) {
    return this.show(message, 'warning', duration);
  }
  
  info(message, duration) {
    return this.show(message, 'info', duration);
  }
}

// Global toast instance
const toast = new ToastNotification();

// ===================================
// LOADING OVERLAY SYSTEM
// ===================================

class LoadingOverlay {
  constructor() {
    this.overlay = this.createOverlay();
  }
  
  createOverlay() {
    let overlay = document.getElementById('loading-overlay');
    if (!overlay) {
      overlay = document.createElement('div');
      overlay.id = 'loading-overlay';
      overlay.className = 'loading-overlay hidden';
      overlay.innerHTML = `
        <div class="bg-surface rounded-lg p-8 flex flex-col items-center gap-4">
          <div class="spinner spinner-lg"></div>
          <p class="text-text-primary font-medium" id="loading-message">Processing...</p>
        </div>
      `;
      document.body.appendChild(overlay);
    }
    return overlay;
  }
  
  show(message = 'Processing...') {
    const messageEl = this.overlay.querySelector('#loading-message');
    if (messageEl) {
      messageEl.textContent = message;
    }
    this.overlay.classList.remove('hidden');
  }
  
  hide() {
    this.overlay.classList.add('hidden');
  }
}

// Global loading instance
const loading = new LoadingOverlay();

// ===================================
// FORM VALIDATION SYSTEM
// ===================================

class FormValidator {
  constructor(form) {
    this.form = form;
    this.fields = form.querySelectorAll('[data-validate]');
    this.init();
  }
  
  init() {
    this.fields.forEach(field => {
      field.addEventListener('blur', () => this.validateField(field));
      field.addEventListener('input', () => this.clearError(field));
    });
    
    this.form.addEventListener('submit', (e) => {
      if (!this.validateForm()) {
        e.preventDefault();
      }
    });
  }
  
  validateField(field) {
    const rules = field.dataset.validate.split('|');
    let isValid = true;
    let message = '';
    
    for (const rule of rules) {
      if (rule === 'required' && !field.value.trim()) {
        isValid = false;
        message = 'This field is required';
        break;
      }
      
      if (rule === 'email' && !this.isValidEmail(field.value)) {
        isValid = false;
        message = 'Please enter a valid email address';
        break;
      }
      
      if (rule.startsWith('min:')) {
        const min = parseInt(rule.split(':')[1]);
        if (field.value.length < min) {
          isValid = false;
          message = `Minimum ${min} characters required`;
          break;
        }
      }
      
      if (rule.startsWith('max:')) {
        const max = parseInt(rule.split(':')[1]);
        if (field.value.length > max) {
          isValid = false;
          message = `Maximum ${max} characters allowed`;
          break;
        }
      }
    }
    
    if (!isValid) {
      this.showError(field, message);
    } else {
      this.showSuccess(field);
    }
    
    return isValid;
  }
  
  isValidEmail(email) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
  }
  
  showError(field, message) {
    field.classList.add('error');
    field.classList.remove('success');
    
    let errorMsg = field.parentElement.querySelector('.validation-message');
    if (!errorMsg) {
      errorMsg = document.createElement('div');
      errorMsg.className = 'validation-message error';
      field.parentElement.appendChild(errorMsg);
    }
    
    errorMsg.innerHTML = `<i class="fas fa-exclamation-circle"></i> ${message}`;
  }
  
  showSuccess(field) {
    field.classList.add('success');
    field.classList.remove('error');
    
    const errorMsg = field.parentElement.querySelector('.validation-message');
    if (errorMsg) {
      errorMsg.remove();
    }
  }
  
  clearError(field) {
    field.classList.remove('error', 'success');
    const errorMsg = field.parentElement.querySelector('.validation-message');
    if (errorMsg) {
      errorMsg.remove();
    }
  }
  
  validateForm() {
    let isValid = true;
    this.fields.forEach(field => {
      if (!this.validateField(field)) {
        isValid = false;
      }
    });
    return isValid;
  }
}

// ===================================
// DRAG AND DROP FILE UPLOAD
// ===================================

class FileUploadZone {
  constructor(element) {
    this.element = element;
    this.input = element.querySelector('input[type="file"]');
    this.init();
  }
  
  init() {
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
      this.element.addEventListener(eventName, this.preventDefaults, false);
    });
    
    ['dragenter', 'dragover'].forEach(eventName => {
      this.element.addEventListener(eventName, () => {
        this.element.classList.add('drag-over');
      }, false);
    });
    
    ['dragleave', 'drop'].forEach(eventName => {
      this.element.addEventListener(eventName, () => {
        this.element.classList.remove('drag-over');
      }, false);
    });
    
    this.element.addEventListener('drop', this.handleDrop.bind(this), false);
  }
  
  preventDefaults(e) {
    e.preventDefault();
    e.stopPropagation();
  }
  
  handleDrop(e) {
    const files = e.dataTransfer.files;
    if (this.input && files.length > 0) {
      this.input.files = files;
      this.element.dispatchEvent(new Event('fileSelected', { bubbles: true }));
    }
  }
}

// ===================================
// BUTTON LOADING STATE
// ===================================

function setButtonLoading(button, loading = true) {
  if (loading) {
    button.dataset.originalText = button.innerHTML;
    button.classList.add('btn-loading');
    button.disabled = true;
  } else {
    button.classList.remove('btn-loading');
    button.disabled = false;
    if (button.dataset.originalText) {
      button.innerHTML = button.dataset.originalText;
    }
  }
}

// ===================================
// SMOOTH SCROLL TO ELEMENT
// ===================================

function scrollToElement(element, offset = 0) {
  const elementPosition = element.getBoundingClientRect().top;
  const offsetPosition = elementPosition + window.pageYOffset - offset;
  
  window.scrollTo({
    top: offsetPosition,
    behavior: 'smooth'
  });
}

// ===================================
// COPY TO CLIPBOARD
// ===================================

async function copyToClipboard(text) {
  try {
    await navigator.clipboard.writeText(text);
    toast.success('Copied to clipboard!');
    return true;
  } catch (err) {
    toast.error('Failed to copy to clipboard');
    return false;
  }
}

// ===================================
// DEBOUNCE FUNCTION
// ===================================

function debounce(func, wait) {
  let timeout;
  return function executedFunction(...args) {
    const later = () => {
      clearTimeout(timeout);
      func(...args);
    };
    clearTimeout(timeout);
    timeout = setTimeout(later, wait);
  };
}

// ===================================
// THROTTLE FUNCTION
// ===================================

function throttle(func, limit) {
  let inThrottle;
  return function(...args) {
    if (!inThrottle) {
      func.apply(this, args);
      inThrottle = true;
      setTimeout(() => inThrottle = false, limit);
    }
  };
}

// ===================================
// FORMAT FILE SIZE
// ===================================

function formatFileSize(bytes) {
  if (bytes === 0) return '0 Bytes';
  const k = 1024;
  const sizes = ['Bytes', 'KB', 'MB', 'GB'];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}

// ===================================
// FORMAT DATE
// ===================================

function formatDate(date, format = 'short') {
  const d = new Date(date);
  const options = {
    short: { year: 'numeric', month: 'short', day: 'numeric' },
    long: { year: 'numeric', month: 'long', day: 'numeric', hour: '2-digit', minute: '2-digit' },
    time: { hour: '2-digit', minute: '2-digit' }
  };
  return d.toLocaleDateString('en-US', options[format] || options.short);
}

// ===================================
// MODAL UTILITIES
// ===================================

function openModal(modalId) {
  const modal = document.getElementById(modalId);
  if (modal) {
    modal.classList.remove('hidden');
    document.body.style.overflow = 'hidden';
    
    // Animate modal content
    const content = modal.querySelector('.modal-content');
    if (content) {
      setTimeout(() => {
        content.classList.remove('scale-95');
        content.classList.add('scale-100');
      }, 10);
    }
  }
}

function closeModal(modalId) {
  const modal = document.getElementById(modalId);
  if (modal) {
    const content = modal.querySelector('.modal-content');
    if (content) {
      content.classList.remove('scale-100');
      content.classList.add('scale-95');
    }
    
    setTimeout(() => {
      modal.classList.add('hidden');
      document.body.style.overflow = '';
    }, 200);
  }
}

// ===================================
// TABLE SORTING
// ===================================

function sortTable(table, columnIndex, direction = 'asc') {
  const tbody = table.querySelector('tbody');
  const rows = Array.from(tbody.querySelectorAll('tr'));
  
  rows.sort((a, b) => {
    const aValue = a.cells[columnIndex].textContent.trim();
    const bValue = b.cells[columnIndex].textContent.trim();
    
    // Try to parse as numbers
    const aNum = parseFloat(aValue);
    const bNum = parseFloat(bValue);
    
    if (!isNaN(aNum) && !isNaN(bNum)) {
      return direction === 'asc' ? aNum - bNum : bNum - aNum;
    }
    
    // Sort as strings
    return direction === 'asc' 
      ? aValue.localeCompare(bValue)
      : bValue.localeCompare(aValue);
  });
  
  rows.forEach(row => tbody.appendChild(row));
}

// ===================================
// INITIALIZE ON DOM READY
// ===================================

document.addEventListener('DOMContentLoaded', function() {
  // Initialize form validators
  document.querySelectorAll('form[data-validate]').forEach(form => {
    new FormValidator(form);
  });
  
  // Initialize file upload zones
  document.querySelectorAll('.drop-zone').forEach(zone => {
    new FileUploadZone(zone);
  });
  
  // Add ripple effect to buttons
  document.querySelectorAll('.btn-primary, .btn-secondary').forEach(button => {
    button.classList.add('btn-ripple');
  });
  
  // Close modals on backdrop click
  document.querySelectorAll('.modal-backdrop').forEach(modal => {
    modal.addEventListener('click', function(e) {
      if (e.target === modal) {
        closeModal(modal.id);
      }
    });
  });
  
  // Add smooth scroll to anchor links
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
      const href = this.getAttribute('href');
      if (href !== '#' && href !== '#!') {
        e.preventDefault();
        const target = document.querySelector(href);
        if (target) {
          scrollToElement(target, 80);
        }
      }
    });
  });
  
  // Initialize tooltips (if needed)
  initializeTooltips();
  
  // Add keyboard shortcuts
  document.addEventListener('keydown', function(e) {
    // ESC to close modals
    if (e.key === 'Escape') {
      document.querySelectorAll('.modal-backdrop:not(.hidden)').forEach(modal => {
        closeModal(modal.id);
      });
    }
  });
});

// ===================================
// TOOLTIP INITIALIZATION
// ===================================

function initializeTooltips() {
  document.querySelectorAll('[data-tooltip]').forEach(element => {
    element.addEventListener('mouseenter', function() {
      const tooltip = document.createElement('div');
      tooltip.className = 'tooltip';
      tooltip.textContent = this.dataset.tooltip;
      tooltip.style.position = 'absolute';
      tooltip.style.zIndex = '9999';
      tooltip.style.backgroundColor = 'var(--color-text-primary)';
      tooltip.style.color = 'white';
      tooltip.style.padding = '0.5rem 0.75rem';
      tooltip.style.borderRadius = 'var(--border-radius)';
      tooltip.style.fontSize = '0.875rem';
      tooltip.style.whiteSpace = 'nowrap';
      
      document.body.appendChild(tooltip);
      
      const rect = this.getBoundingClientRect();
      tooltip.style.top = (rect.top - tooltip.offsetHeight - 8) + 'px';
      tooltip.style.left = (rect.left + (rect.width - tooltip.offsetWidth) / 2) + 'px';
      
      this.tooltipElement = tooltip;
    });
    
    element.addEventListener('mouseleave', function() {
      if (this.tooltipElement) {
        this.tooltipElement.remove();
        this.tooltipElement = null;
      }
    });
  });
}

// ===================================
// EXPORT UTILITIES
// ===================================

window.MeritoUI = {
  toast,
  loading,
  FormValidator,
  FileUploadZone,
  setButtonLoading,
  scrollToElement,
  copyToClipboard,
  debounce,
  throttle,
  formatFileSize,
  formatDate,
  openModal,
  closeModal,
  sortTable
};
