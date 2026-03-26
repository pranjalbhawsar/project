/**
 * API Integration Module
 * Handles all communication with Django REST Framework backend
 */

const API_BASE_URL = 'http://localhost:8000/api';

class CuratedTableAPI {
  constructor() {
    // Always load fresh token from localStorage on initialization
    this.token = localStorage.getItem('access_token');
    this.refreshToken = localStorage.getItem('refresh_token');
  }

  // ==================== Token Management ====================
  
  getToken() {
    return localStorage.getItem('access_token');
  }

  getRefreshToken() {
    return localStorage.getItem('refresh_token');
  }

  setTokens(accessToken, refreshToken) {
    localStorage.setItem('access_token', accessToken);
    localStorage.setItem('refresh_token', refreshToken);
    this.token = accessToken;
    this.refreshToken = refreshToken;
  }

  clearTokens() {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    localStorage.removeItem('user_data');
    this.token = null;
    this.refreshToken = null;
  }

  isAuthenticated() {
    return !!this.token;
  }

  // ==================== Request Handling ====================

  async refreshAccessToken() {
    if (!this.refreshToken) {
      return false;
    }

    try {
      const response = await fetch(`${API_BASE_URL}/token/refresh/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ refresh: this.refreshToken }),
      });

      if (response.ok) {
        const data = await response.json();
        this.token = data.access;
        localStorage.setItem('access_token', data.access);
        return true;
      } else {
        this.clearTokens();
        return false;
      }
    } catch (error) {
      console.error('Token refresh error:', error);
      this.clearTokens();
      return false;
    }
  }

  getHeaders(isFormData = false) {
    const headers = {
      'Accept': 'application/json',
    };

    if (!isFormData) {
      headers['Content-Type'] = 'application/json';
    }

    if (this.token) {
      headers['Authorization'] = `Bearer ${this.token}`;
    }

    return headers;
  }

  async request(endpoint, options = {}) {
    const url = `${API_BASE_URL}${endpoint}`;
    const isFormData = options.body instanceof FormData;
    
    let response = await fetch(url, {
      ...options,
      headers: this.getHeaders(isFormData),
    });

    // Handle token expiration
    if (response.status === 401) {
      const refreshed = await this.refreshAccessToken();
      if (refreshed) {
        response = await fetch(url, {
          ...options,
          headers: this.getHeaders(isFormData),
        });
      } else {
        window.location.href = '/pages/login.html';
        throw new Error('Authentication failed');
      }
    }

    if (!response.ok) {
      const error = await response.json().catch(() => ({}));
      
      // Handle validation errors (400 Bad Request)
      if (response.status === 400 && typeof error === 'object') {
        const messages = [];
        for (const [field, fieldErrors] of Object.entries(error)) {
          if (Array.isArray(fieldErrors)) {
            messages.push(`${field}: ${fieldErrors.join(', ')}`);
          } else if (typeof fieldErrors === 'string') {
            messages.push(`${field}: ${fieldErrors}`);
          } else if (typeof fieldErrors === 'object') {
            messages.push(`${field}: ${JSON.stringify(fieldErrors)}`);
          }
        }
        throw new Error(messages.length > 0 ? messages.join('\n') : 'Validation error');
      }
      
      throw new Error(error.detail || error.message || `HTTP Error: ${response.status}`);
    }

    return response.json();
  }

  // ==================== Authentication ====================

  async register(userData) {
    return this.request('/users/register/', {
      method: 'POST',
      body: JSON.stringify(userData),
    });
  }

  async login(email, password) {
    try {
      console.log('[Auth] Attempting login with email:', email);
      const response = await fetch(`${API_BASE_URL}/token/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, password }),
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        console.error('[Auth] Login response error:', errorData);
        
        // Build error message from response
        let errorMessage = 'Invalid credentials';
        if (typeof errorData === 'object') {
          if (errorData.detail) {
            errorMessage = errorData.detail;
          } else if (errorData.email) {
            errorMessage = Array.isArray(errorData.email) ? errorData.email[0] : errorData.email;
          } else if (errorData.password) {
            errorMessage = Array.isArray(errorData.password) ? errorData.password[0] : errorData.password;
          } else if (errorData.non_field_errors) {
            errorMessage = Array.isArray(errorData.non_field_errors) ? errorData.non_field_errors[0] : errorData.non_field_errors;
          }
        }
        throw new Error(errorMessage);
      }

      const data = await response.json();
      console.log('[Auth] Login successful, storing tokens');
      this.setTokens(data.access, data.refresh);
      return data;
    } catch (error) {
      console.error('[Auth] Login error:', error);
      throw error;
    }
  }

  async logout() {
    try {
      // Clear tokens from memory and storage
      this.clearTokens();
      return { success: true };
    } catch (error) {
      console.error('Error during logout:', error);
      throw error;
    }
  }

  async getCurrentUser() {
    return this.request('/users/users/me/');
  }

  async updateProfile(userData) {
    return this.request('/users/users/me/', {
      method: 'PATCH',
      body: JSON.stringify(userData),
    });
  }

  async changePassword(oldPassword, newPassword) {
    return this.request('/users/users/change_password/', {
      method: 'POST',
      body: JSON.stringify({
        old_password: oldPassword,
        new_password: newPassword,
      }),
    });
  }

  // ==================== Menu ====================

  async getMenuCategories() {
    return this.request('/menu/categories/');
  }

  async getMenuItems(categoryId = null, filters = {}) {
    let endpoint = '/menu/items/';
    const params = new URLSearchParams();

    if (categoryId) {
      params.append('category_id', categoryId);
    }

    if (filters.dietary_restriction) {
      params.append('dietary_restriction', filters.dietary_restriction);
    }

    if (filters.search) {
      params.append('search', filters.search);
    }

    if (params.toString()) {
      endpoint += `?${params.toString()}`;
    }

    return this.request(endpoint);
  }

  async getFeaturedItems() {
    return this.request('/menu/items/featured/');
  }

  async getSeasonalItems() {
    return this.request('/menu/items/seasonal/');
  }

  async getMenuItemDetail(itemId) {
    return this.request(`/menu/items/${itemId}/`);
  }

  async getMenuIngredients() {
    return this.request('/menu/ingredients/');
  }

  async getPairingRecommendations(itemId) {
    return this.request(`/menu/items/${itemId}/pairing_recommendations/`);
  }

  // ==================== Reservations ====================

  async getReservations() {
    if (!this.isAuthenticated()) {
      throw new Error('Authentication required');
    }
    return this.request('/reservations/reservations/');
  }

  async createReservation(reservationData) {
    return this.request('/reservations/reservations/', {
      method: 'POST',
      body: JSON.stringify(reservationData),
    });
  }

  async updateReservation(reservationId, data) {
    return this.request(`/reservations/reservations/${reservationId}/`, {
      method: 'PATCH',
      body: JSON.stringify(data),
    });
  }

  async cancelReservation(reservationId, reason) {
    return this.request(`/reservations/reservations/${reservationId}/cancel/`, {
      method: 'POST',
      body: JSON.stringify({ reason }),
    });
  }

  async getAvailableSlots(date, partySize) {
    const params = new URLSearchParams({ date, party_size: partySize });
    return this.request(`/reservations/available-slots/?${params.toString()}`);
  }

  async getRestaurantHours() {
    return this.request('/reservations/hours/');
  }

  // ==================== Restaurant ====================

  async getRestaurantProfile() {
    return this.request('/restaurant/profile/');
  }

  async submitContactInquiry(inquiryData) {
    return this.request('/restaurant/inquiries/', {
      method: 'POST',
      body: JSON.stringify(inquiryData),
    });
  }

  async subscribeNewsletter(email) {
    return this.request('/restaurant/newsletter/subscribe/', {
      method: 'POST',
      body: JSON.stringify({ email }),
    });
  }

  async unsubscribeNewsletter(email) {
    return this.request('/restaurant/newsletter/unsubscribe/', {
      method: 'POST',
      body: JSON.stringify({ email }),
    });
  }

  async getBlogPosts(published = true) {
    const params = new URLSearchParams();
    if (published) {
      params.append('published', 'true');
    }
    let endpoint = '/restaurant/blog/';
    if (params.toString()) {
      endpoint += `?${params.toString()}`;
    }
    return this.request(endpoint);
  }

  async submitReview(reviewData) {
    return this.request('/restaurant/reviews/', {
      method: 'POST',
      body: JSON.stringify(reviewData),
    });
  }

  async getApprovedReviews() {
    return this.request('/restaurant/reviews/?is_approved=true');
  }
}

// Global API instance
const api = new CuratedTableAPI();
