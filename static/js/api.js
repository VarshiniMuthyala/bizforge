/**
 * BizForge API Client
 * Handles all API requests with authentication
 */

class BizForgeAPI {
  constructor() {
    this.baseURL = window.location.origin;
    this.token = localStorage.getItem('access_token');
  }

  // Helper: Get auth headers
  getHeaders(includeAuth = true) {
    const headers = {
      'Content-Type': 'application/json',
    };

    if (includeAuth && this.token) {
      headers['Authorization'] = `Bearer ${this.token}`;
    }

    return headers;
  }

  // Helper: Handle response
  async handleResponse(response) {
    if (!response.ok) {
      const error = await response.json().catch(() => ({ detail: 'Request failed' }));
      throw new Error(error.detail || 'Request failed');
    }

    // Handle 204 No Content
    if (response.status === 204) {
      return null;
    }

    return response.json();
  }

  // ============================================================================
  // AUTHENTICATION
  // ============================================================================

  async register(email, username, password) {
    const response = await fetch(`${this.baseURL}/api/auth/register`, {
      method: 'POST',
      headers: this.getHeaders(false),
      body: JSON.stringify({ email, username, password }),
    });

    return this.handleResponse(response);
  }

  async login(username, password) {
    const formData = new URLSearchParams();
    formData.append('username', username);
    formData.append('password', password);

    const response = await fetch(`${this.baseURL}/api/auth/login`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
      body: formData,
    });

    const data = await this.handleResponse(response);

    if (data.access_token) {
      this.token = data.access_token;
      localStorage.setItem('access_token', data.access_token);
    }

    return data;
  }

  async getMe() {
    const response = await fetch(`${this.baseURL}/api/auth/me`, {
      headers: this.getHeaders(),
    });

    return this.handleResponse(response);
  }

  logout() {
    this.token = null;
    localStorage.removeItem('access_token');
    window.location.href = '/login';
  }

  isAuthenticated() {
    return !!this.token;
  }

  // ============================================================================
  // AI GENERATION
  // ============================================================================

  async generateBrand(industry, keywords, style = 'modern') {
    const response = await fetch(`${this.baseURL}/api/generate/brand`, {
      method: 'POST',
      headers: this.getHeaders(),
      body: JSON.stringify({ industry, keywords, style }),
    });

    return this.handleResponse(response);
  }

  async generateLogo(brand_name, industry, style = 'modern') {
    const response = await fetch(`${this.baseURL}/api/generate/logo`, {
      method: 'POST',
      headers: this.getHeaders(),
      body: JSON.stringify({ brand_name, industry, style }),
    });

    return this.handleResponse(response);
  }

  async generateContent(content_type, brand_name, topic, tone = 'professional') {
    const response = await fetch(`${this.baseURL}/api/generate/content`, {
      method: 'POST',
      headers: this.getHeaders(),
      body: JSON.stringify({ content_type, brand_name, topic, tone }),
    });

    return this.handleResponse(response);
  }

  async analyzeSentiment(text) {
    const response = await fetch(`${this.baseURL}/api/analyze/sentiment`, {
      method: 'POST',
      headers: this.getHeaders(),
      body: JSON.stringify({ text }),
    });

    return this.handleResponse(response);
  }

  async chat(message, context = null) {
    const response = await fetch(`${this.baseURL}/api/chat`, {
      method: 'POST',
      headers: this.getHeaders(),
      body: JSON.stringify({ message, context }),
    });

    return this.handleResponse(response);
  }

  // ============================================================================
  // SAVED ITEMS
  // ============================================================================

  async saveItem(item_type, content, item_metadata = null) {
    const response = await fetch(`${this.baseURL}/api/saved`, {
      method: 'POST',
      headers: this.getHeaders(),
      body: JSON.stringify({ item_type, content, item_metadata }),
    });

    return this.handleResponse(response);
  }

  async getSavedItems() {
    const response = await fetch(`${this.baseURL}/api/saved`, {
      headers: this.getHeaders(),
    });

    return this.handleResponse(response);
  }

  async deleteSavedItem(itemId) {
    const response = await fetch(`${this.baseURL}/api/saved/${itemId}`, {
      method: 'DELETE',
      headers: this.getHeaders(),
    });

    return this.handleResponse(response);
  }

  // ============================================================================
  // PROJECTS
  // ============================================================================

  async createProject(projectData) {
    const response = await fetch(`${this.baseURL}/api/projects`, {
      method: 'POST',
      headers: this.getHeaders(),
      body: JSON.stringify(projectData),
    });

    return this.handleResponse(response);
  }

  async getProjects() {
    const response = await fetch(`${this.baseURL}/api/projects`, {
      headers: this.getHeaders(),
    });

    return this.handleResponse(response);
  }

  async getProject(projectId) {
    const response = await fetch(`${this.baseURL}/api/projects/${projectId}`, {
      headers: this.getHeaders(),
    });

    return this.handleResponse(response);
  }

  async updateProject(projectId, projectData) {
    const response = await fetch(`${this.baseURL}/api/projects/${projectId}`, {
      method: 'PUT',
      headers: this.getHeaders(),
      body: JSON.stringify(projectData),
    });

    return this.handleResponse(response);
  }

  async deleteProject(projectId) {
    const response = await fetch(`${this.baseURL}/api/projects/${projectId}`, {
      method: 'DELETE',
      headers: this.getHeaders(),
    });

    return this.handleResponse(response);
  }

  // ============================================================================
  // HEALTH CHECK
  // ============================================================================

  async healthCheck() {
    const response = await fetch(`${this.baseURL}/api/health`);
    return this.handleResponse(response);
  }
}

// Create global API instance
const api = new BizForgeAPI();

// Helper: Show toast notification
function showToast(message, type = 'info') {
  const toast = document.createElement('div');
  toast.className = `toast toast-${type} animate-fade-in`;
  toast.textContent = message;
  toast.style.cssText = `
    position: fixed;
    top: 20px;
    right: 20px;
    padding: 1rem 1.5rem;
    background-color: ${type === 'error' ? 'var(--color-error)' : type === 'success' ? 'var(--color-success)' : 'var(--color-accent-primary)'};
    color: white;
    border-radius: var(--radius-lg);
    box-shadow: var(--shadow-xl);
    z-index: 1000;
    font-weight: 600;
  `;

  document.body.appendChild(toast);

  setTimeout(() => {
    toast.style.opacity = '0';
    setTimeout(() => toast.remove(), 300);
  }, 3000);
}

// Helper: Show loading spinner
function showLoading(element) {
  const spinner = document.createElement('div');
  spinner.className = 'spinner';
  spinner.style.margin = '2rem auto';
  element.innerHTML = '';
  element.appendChild(spinner);
}

// Helper: Check authentication and redirect
function requireAuth() {
  if (!api.isAuthenticated()) {
    window.location.href = '/login';
    return false;
  }
  return true;
}
