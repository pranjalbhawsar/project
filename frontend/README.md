# Dhurandhar Hotel - Frontend

A modern, responsive web frontend for "Dhurandhar Hotel" restaurant website built with HTML5, Tailwind CSS, and vanilla JavaScript.

## Features

- **Responsive Design**: Mobile-first design that works on all devices
- **Modern UI/UX**: Clean, editorial-style interface with Material Design icons
- **JWT Authentication**: Secure token-based authentication
- **Real-time API Integration**: Seamless communication with Django REST Framework backend
- **Menu Management**: Browse seasonal menu with categories and filtering
- **Reservation System**: Book tables with real-time availability checking
- **User Accounts**: Registration, login, and profile management
- **Newsletter Signup**: Email subscription management
- **Contact Forms**: Submit inquiries directly from the website

## Project Structure

```
frontend/
├── assets/
│   ├── css/
│   └── js/
│       ├── api.js              # API integration module
│       └── utils.js            # Utility functions
├── pages/
│   ├── index.html              # Home page
│   ├── menu.html               # Menu page
│   ├── reservations.html       # Reservations page
│   ├── contact.html            # Contact page
│   ├── login.html              # Login page
│   └── register.html           # Registration page
├── .env.example                # Environment variables template
└── README.md                   # This file
```

## Setup Instructions

### 1. Prerequisites

- Modern web browser (Chrome, Firefox, Safari, Edge)
- Backend API running on `http://localhost:8000`

### 2. Installation

Since this is a frontend-only application without build tools, simply:

1. **Copy the frontend folder** to your web server or local development directory
2. **No dependencies to install** - all libraries are loaded via CDN

### 3. Configuration

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Update the API URL in `assets/js/api.js` if your backend is running on a different port:
   ```javascript
   const API_BASE_URL = 'http://localhost:8000/api';
   ```

### 4. Running Locally

#### Option A: Using Python's built-in server (Recommended)

```bash
# Navigate to the frontend directory
cd frontend

# Run Python's HTTP server
python -m http.server 8080

# Open in browser: http://localhost:8080/pages/index.html
```

#### Option B: Using Node.js http-server

```bash
# Install globally (if not already installed)
npm install -g http-server

# Run from frontend directory
http-server

# Open in browser: http://localhost:8080/pages/index.html
```

#### Option C: Using VS Code Live Server Extension

1. Install "Live Server" extension in VS Code
2. Right-click on `pages/index.html` and select "Open with Live Server"

## API Integration

### Module: `assets/js/api.js`

The API module handles all communication with the backend:

```javascript
// Initialize and use globally
const api = new CuratedTableAPI();

// Authentication
await api.login(email, password);
await api.register(userData);
await api.logout();

// Menu
const categories = await api.getMenuCategories();
const items = await api.getMenuItems(categoryId);

// Reservations
const slots = await api.getAvailableSlots(date, partySize);
await api.createReservation(reservationData);

// Restaurant Info
const profile = await api.getRestaurantProfile();
await api.submitContactInquiry(inquiryData);
```

### Authentication Flow

1. **Login**: User credentials sent to backend, receive JWT tokens
2. **Storage**: Tokens stored in `localStorage`
3. **Requests**: Token automatically added to request headers
4. **Refresh**: Automatic token refresh on expiration
5. **Logout**: Tokens cleared from storage

Tokens:
- **Access Token**: Short-lived (1 hour), used for API requests
- **Refresh Token**: Long-lived (7 days), used to get new access tokens

### Common API Patterns

```javascript
// Handle authentication
if (api.isAuthenticated()) {
  // User is logged in
}

// Make authenticated requests
try {
  const user = await api.getCurrentUser();
} catch (error) {
  // Handle error (e.g., redirect to login)
}

// Form submission with validation
try {
  await api.submitContactInquiry(data);
  showNotification('Success!', 'success');
} catch (error) {
  showNotification(error.message, 'error');
}
```

## Pages Overview

### Home (`pages/index.html`)
- Landing page with hero section
- Newsletter subscription
- Navigation to other sections
- About section

### Menu (`pages/menu.html`)
- Display all menu categories
- List menu items with descriptions and prices
- Show dietary restrictions (vegetarian, vegan)
- Real-time loading from API

### Reservations (`pages/reservations.html`)
- Date and party size input
- Real-time availability checking
- Time slot selection based on availability
- Special requests/dietary notes field
- Confirmation and email notification

### Contact (`pages/contact.html`)
- Restaurant location and hours
- Contact form with inquiry types:
  - General Inquiry
  - Private Dining
  - Press & Media
  - Careers
  - Feedback
- Address and phone number

### Login (`pages/login.html`)
- Email and password input
- Secure JWT authentication
- Redirect to home on success
- Link to registration page

### Register (`pages/register.html`)
- Full name, email, password input
- Password confirmation
- Input validation
- Automatic login after registration

## Utility Functions

### Notifications

```javascript
// Display notification to user
showNotification('Operation successful!', 'success'); // success, error, warning, info
```

### Loading States

```javascript
// Show loading spinner
showLoadingSpinner();

// Hide loading spinner
hideLoadingSpinner();
```

### Authentication Helpers

```javascript
// Check authentication status
redirectIfNotAuthenticated(); // Redirect to login if not authenticated
redirectIfAuthenticated();    // Redirect to home if already authenticated

// Update UI based on auth status
updateAuthUI(); // Show/hide auth-related elements
```

### Form Helpers

```javascript
// Validate email
validateEmail('user@example.com'); // Returns boolean

// Validate password
validatePassword('password123');    // Returns boolean

// Get form data
const data = getFormData(formElement); // Returns object

// Set form errors
setFormErrors(formElement, { email: ['Invalid email'] });
```

### Date/Time Helpers

```javascript
// Format dates and times
formatDate('2024-01-15');           // "Monday, January 15, 2024"
formatTime('14:30');                // "2:30 PM"
formatDateTime('2024-01-15T14:30'); // "Jan 15, 2024, 02:30 PM"

// Get minimum reservation date
getMinReservationDate(); // Tomorrow's date in YYYY-MM-DD format
```

## CORS Configuration

The frontend is configured to communicate with the backend at `http://localhost:8000`. The backend must have CORS enabled for:
- Origin: `http://localhost:3000` (or wherever the frontend is hosted)
- Methods: `GET`, `POST`, `PATCH`, `DELETE`
- Headers: `Authorization`, `Content-Type`

### Backend CORS Settings (Django)

```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:8080",
    "http://127.0.0.1:3000",
]
```

## Browser Support

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Performance Considerations

- **Lazy Loading**: Images are loaded on demand
- **CDN Resources**: Fonts and libraries loaded from CDN
- **Local Storage**: Tokens cached locally to reduce API calls
- **Responsive Images**: Multiple image sizes for different devices
- **CSS Optimization**: Tailwind CSS provides optimized styles

## Security Considerations

1. **Token Storage**: JWT tokens stored in `localStorage`
   - Vulnerable to XSS attacks
   - Consider moving to httpOnly cookies for production
   
2. **HTTPS**: Always use HTTPS in production

3. **CORS**: Properly configure CORS on backend

4. **Input Validation**: All user inputs validated on client and server

5. **CSP Headers**: Implement Content Security Policy on server

## Troubleshooting

### API Connection Issues

**Problem**: "Failed to fetch" or CORS errors  
**Solution**:
1. Ensure backend is running on `http://localhost:8000`
2. Check CORS configuration in backend
3. Verify API URL in `assets/js/api.js`

### Authentication Issues

**Problem**: Stuck on login page  
**Solution**:
1. Check network tab for failed API calls
2. Verify credentials
3. Check backend token configuration

### Menu Not Loading

**Problem**: Menu page shows "Loading..." indefinitely  
**Solution**:
1. Check browser console for errors
2. Verify backend is running
3. Check network requests in browser DevTools

### Reservation Availability Issues

**Problem**: No time slots showing  
**Solution**:
1. Ensure restaurant hours are configured in backend
2. Check that time slots exist for selected date
3. Verify party size is available

## Development

### Adding New Pages

1. Create HTML file in `pages/` directory
2. Include API module: `<script src="../assets/js/api.js"></script>`
3. Include utils: `<script src="../assets/js/utils.js"></script>`
4. Use API functions to fetch data as needed

### Customizing Styles

All styling uses Tailwind CSS classes. To customize:

1. Colors defined in Tailwind config in HTML head
2. Modify color values to match brand guidelines
3. Font families can be changed in Tailwind config

### Adding API Endpoints

1. Update `assets/js/api.js` with new endpoints
2. Follow existing patterns for request handling
3. Include error handling and token refresh

## Production Deployment

### Before Deploying

1. Update API URL:
   ```javascript
   const API_BASE_URL = 'https://api.example.com/api';
   ```

2. Update CORS configuration on backend:
   ```python
   CORS_ALLOWED_ORIGINS = [
       "https://yourdomain.com",
   ]
   ```

3. Enable HTTPS
4. Set secure cookie flags for production
5. Update environment variables

### Deployment Options

- **Static Hosting**: AWS S3 + CloudFront, Netlify, Vercel
- **Web Server**: Apache, Nginx, Node.js
- **Docker**: Use provided Dockerfile

## Testing

### Manual Testing

1. Test all forms with valid/invalid inputs
2. Test authentication flow (login, register, logout)
3. Test menu loading and filtering
4. Test reservation booking flow
5. Test contact form submission
6. Test on different browsers and devices

### Browser DevTools

- Check Console for errors
- Monitor Network tab for API calls
- Check Local Storage for tokens
- Test responsive design

## Version History

- **1.0.0** - Initial release with core features

## Support

For issues or questions:
1. Check troubleshooting section
2. Review backend API documentation
3. Check browser console for errors
4. Verify network requests in DevTools

## License

© 2024 Dhurandhar Hotel. All rights reserved.

## Resources

- [Tailwind CSS Docs](https://tailwindcss.com/docs)
- [Material Symbols](https://fonts.google.com/icons)
- [JWT Authentication](https://jwt.io/)
- [Django REST Framework](https://www.django-rest-framework.org/)
