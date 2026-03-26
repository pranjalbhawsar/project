/**
 * Utility Functions
 * Common helpers for all pages
 */

// ==================== UI Helpers ====================

function showNotification(message, type = 'success', duration = 3000) {
  const notification = document.createElement('div');
  notification.textContent = message;
  notification.className = `fixed top-6 right-6 px-6 py-4 rounded-lg text-sm font-medium z-50 animate-in fade-in slide-in-from-top-5 ${
    type === 'success' ? 'bg-primary text-on-primary' :
    type === 'error' ? 'bg-error text-on-error' :
    type === 'warning' ? 'bg-secondary text-on-secondary' :
    'bg-primary text-on-primary'
  }`;

  document.body.appendChild(notification);

  setTimeout(() => {
    notification.remove();
  }, duration);
}

function showLoadingSpinner() {
  const spinner = document.createElement('div');
  spinner.id = 'loading-spinner';
  spinner.innerHTML = `
    <div class="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
      <div class="bg-surface rounded-lg p-8 flex flex-col items-center gap-4">
        <div class="animate-spin">
          <span class="material-symbols-outlined text-4xl text-primary">hourglass_bottom</span>
        </div>
        <p class="text-on-surface font-medium">Loading...</p>
      </div>
    </div>
  `;
  document.body.appendChild(spinner);
}

function hideLoadingSpinner() {
  const spinner = document.getElementById('loading-spinner');
  if (spinner) spinner.remove();
}

function showModal(title, content, buttons = []) {
  const modal = document.createElement('div');
  modal.id = 'modal';
  modal.innerHTML = `
    <div class="fixed inset-0 bg-black/50 flex items-center justify-center z-50">
      <div class="bg-surface-container-lowest rounded-lg p-8 max-w-md w-full mx-4">
        <h2 class="text-2xl font-headline text-primary mb-4">${title}</h2>
        <div class="text-on-surface-variant mb-6">${content}</div>
        <div class="flex gap-3 justify-end">
          ${buttons.map(btn => `
            <button class="px-6 py-2 rounded-lg font-medium ${
              btn.type === 'primary' 
                ? 'bg-primary text-on-primary' 
                : 'bg-surface-container text-on-surface'
            }" onclick="document.getElementById('modal').remove(); ${btn.action || ''}">${btn.text}</button>
          `).join('')}
        </div>
      </div>
    </div>
  `;
  document.body.appendChild(modal);
}

// ==================== Auth Helpers ====================

function redirectIfNotAuthenticated() {
  if (!api.isAuthenticated()) {
    window.location.href = '/pages/login.html';
  }
}

function redirectIfAuthenticated() {
  if (api.isAuthenticated()) {
    window.location.href = '/pages/menu.html';
  }
}

async function updateAuthUI() {
  const authButtons = document.querySelectorAll('[data-auth-only]');
  const guestButtons = document.querySelectorAll('[data-guest-only]');
  const isAuth = api.isAuthenticated();

  if (isAuth) {
    authButtons.forEach(btn => btn.style.display = '');
    guestButtons.forEach(btn => btn.style.display = 'none');

    try {
      const user = await api.getCurrentUser();
      const userNameElement = document.getElementById('user-name');
      if (userNameElement && user) {
        userNameElement.textContent = user.first_name || user.email || 'User';
      }
    } catch (error) {
      console.error('Failed to fetch user:', error);
      // If we can't fetch user data, user is likely not authenticated
      api.clearTokens();
      updateAuthUI(); // Recursively update to show login button
    }
  } else {
    authButtons.forEach(btn => btn.style.display = 'none');
    guestButtons.forEach(btn => btn.style.display = '');
  }
}

// ==================== Form Helpers ====================

function validateEmail(email) {
  const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return regex.test(email);
}

function validatePassword(password) {
  return password.length >= 8;
}

function getFormData(formElement) {
  const formData = new FormData(formElement);
  const data = Object.fromEntries(formData);
  return data;
}

function setFormErrors(formElement, errors) {
  // Clear previous errors
  formElement.querySelectorAll('.field-error').forEach(el => el.remove());

  // Set new errors
  for (const [field, messages] of Object.entries(errors)) {
    const fieldElement = formElement.elements[field];
    if (fieldElement) {
      const errorDiv = document.createElement('div');
      errorDiv.className = 'field-error text-error text-sm mt-1';
      errorDiv.textContent = Array.isArray(messages) ? messages[0] : messages;
      fieldElement.style.borderColor = '#ba1a1a';
      fieldElement.parentElement.appendChild(errorDiv);
    }
  }
}

// ==================== Date/Time Helpers ====================

function formatDate(dateString) {
  const date = new Date(dateString);
  return date.toLocaleDateString('en-US', {
    weekday: 'long',
    year: 'numeric',
    month: 'long',
    day: 'numeric',
  });
}

function formatTime(timeString) {
  if (!timeString) return '';
  const [hours, minutes] = timeString.split(':');
  const hour = parseInt(hours);
  const ampm = hour >= 12 ? 'PM' : 'AM';
  const displayHour = hour % 12 || 12;
  return `${displayHour}:${minutes} ${ampm}`;
}

function formatDateTime(dateTimeString) {
  const date = new Date(dateTimeString);
  return date.toLocaleDateString('en-US', {
    month: 'short',
    day: 'numeric',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  });
}

function getMinReservationDate() {
  const date = new Date();
  date.setDate(date.getDate() + 1); // Next day
  return date.toISOString().split('T')[0];
}

// ==================== Number Helpers ====================

function formatPrice(price) {
  return `$${parseFloat(price).toFixed(2)}`;
}

function formatRating(rating) {
  const stars = Math.round(rating);
  return '⭐'.repeat(stars);
}

// ==================== String Helpers ====================

function truncate(str, length = 100) {
  return str.length > length ? str.substring(0, length) + '...' : str;
}

function capitalizeWords(str) {
  return str.replace(/\b\w/g, char => char.toUpperCase());
}

// ==================== Initialization ====================

document.addEventListener('DOMContentLoaded', () => {
  console.log('[Auth] Initializing auth UI...');
  console.log('[Auth] Is authenticated:', api.isAuthenticated());
  
  // Setup logout functionality first (before other UI updates)
  setupLogout();
  
  // Update auth UI and add auth section
  updateAuthUI();
  addAuthSection();
  
  console.log('[Auth] Initialization complete');
});

function setupLogout() {
  // Use event delegation to handle dynamically added logout buttons
  document.addEventListener('click', (event) => {
    if (event.target.matches('[data-logout-btn]')) {
      event.preventDefault();
      console.log('[Auth] Logout clicked');
      handleLogout();
    }
  });
}

async function handleLogout() {
  try {
    console.log('[Auth] Starting logout...');
    showLoadingSpinner();
    
    // Call api logout
    await api.logout();
    console.log('[Auth] Tokens cleared');
    
    showNotification('Logged out successfully', 'success');
    
    // Clear any cached data
    localStorage.removeItem('user_data');
    console.log('[Auth] User data cleared');
    
    // Redirect to login page
    setTimeout(() => {
      console.log('[Auth] Redirecting to login...');
      window.location.href = '/pages/login.html';
    }, 500);
  } catch (error) {
    hideLoadingSpinner();
    console.error('[Auth] Logout error:', error);
    showNotification('Error logging out. Please try again.', 'error');
  }
}

function addAuthSection() {
  // Only add if user is authenticated
  if (!api.isAuthenticated()) {
    console.log('[Auth] User not authenticated, skipping auth section');
    return;
  }
  
  const nav = document.querySelector('nav');
  if (!nav) {
    console.log('[Auth] No nav element found');
    return;
  }
  
  // Don't add auth section if it already exists
  if (nav.querySelector('.auth-section')) {
    console.log('[Auth] Auth section already exists');
    return;
  }
  
  console.log('[Auth] Adding auth section...');
  const authSection = document.createElement('div');
  authSection.className = 'auth-section flex gap-4 items-center ml-auto';
  authSection.innerHTML = `
    <span id="user-name" class="text-sm font-medium text-on-surface-variant">Loading...</span>
    <button data-logout-btn class="text-xs uppercase tracking-widest text-secondary hover:text-primary transition-colors cursor-pointer bg-transparent border-none p-0 font-medium">Logout</button>
  `;
  nav.appendChild(authSection);
  console.log('[Auth] Auth section added');
  
  // Update user name
  api.getCurrentUser().then(user => {
    const userNameEl = authSection.querySelector('#user-name');
    if (userNameEl && user) {
      userNameEl.textContent = user.first_name || user.email || 'User';
      console.log('[Auth] User name set:', userNameEl.textContent);
    }
  }).catch(err => {
    console.error('[Auth] Could not fetch user:', err);
    const userNameEl = authSection.querySelector('#user-name');
    if (userNameEl) {
      userNameEl.textContent = 'User';
    }
  });
}
