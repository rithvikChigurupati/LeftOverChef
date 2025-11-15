/**
 * Timezone utility functions to convert UTC times to user's local timezone
 */

/**
 * Convert UTC datetime string to local timezone and format it
 * @param {string} utcDateTime - ISO 8601 datetime string (UTC)
 * @param {string} format - Format type: 'time', 'date', 'datetime', 'relative'
 * @returns {string} Formatted datetime string
 */
function convertToLocalTime(utcDateTime, format = 'time') {
    if (!utcDateTime) return '';
    
    try {
        const date = new Date(utcDateTime);
        
        // Check if date is valid
        if (isNaN(date.getTime())) {
            console.warn('Invalid date:', utcDateTime);
            return utcDateTime;
        }
        
        const now = new Date();
        const diffMs = now - date;
        const diffMins = Math.floor(diffMs / 60000);
        const diffHours = Math.floor(diffMs / 3600000);
        const diffDays = Math.floor(diffMs / 86400000);
        
        switch (format) {
            case 'time':
                // Format as "11:45 AM"
                return date.toLocaleTimeString('en-US', {
                    hour: 'numeric',
                    minute: '2-digit',
                    hour12: true
                });
            
            case 'date':
                // Format as "Jan 15, 2024"
                return date.toLocaleDateString('en-US', {
                    year: 'numeric',
                    month: 'short',
                    day: 'numeric'
                });
            
            case 'datetime':
                // Format as "Jan 15, 2024, 11:45 AM"
                return date.toLocaleString('en-US', {
                    year: 'numeric',
                    month: 'short',
                    day: 'numeric',
                    hour: 'numeric',
                    minute: '2-digit',
                    hour12: true
                });
            
            case 'relative':
                // Format as "2 hours ago", "3 days ago", etc.
                if (diffMins < 1) return 'just now';
                if (diffMins < 60) return `${diffMins} minute${diffMins !== 1 ? 's' : ''} ago`;
                if (diffHours < 24) return `${diffHours} hour${diffHours !== 1 ? 's' : ''} ago`;
                if (diffDays < 7) return `${diffDays} day${diffDays !== 1 ? 's' : ''} ago`;
                // For older dates, show actual date
                return date.toLocaleDateString('en-US', {
                    year: 'numeric',
                    month: 'short',
                    day: 'numeric'
                });
            
            default:
                return date.toLocaleString('en-US');
        }
    } catch (error) {
        console.error('Error converting time:', error);
        return utcDateTime;
    }
}

/**
 * Initialize timezone conversion for all elements with data-utc-time attribute
 */
function initTimezoneConversion() {
    // Convert all elements with data-utc-time attribute
    document.querySelectorAll('[data-utc-time]').forEach(element => {
        const utcTime = element.getAttribute('data-utc-time');
        const format = element.getAttribute('data-time-format') || 'time';
        const converted = convertToLocalTime(utcTime, format);
        if (converted) {
            element.textContent = converted;
        }
    });
    
    // Convert all elements with data-utc-time-relative attribute (for timesince)
    document.querySelectorAll('[data-utc-time-relative]').forEach(element => {
        const utcTime = element.getAttribute('data-utc-time-relative');
        const converted = convertToLocalTime(utcTime, 'relative');
        if (converted) {
            element.textContent = converted;
        }
    });
}

// Initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initTimezoneConversion);
} else {
    initTimezoneConversion();
}

// Re-initialize after dynamic content loads (for AJAX-loaded content)
if (typeof MutationObserver !== 'undefined') {
    const observer = new MutationObserver(function(mutations) {
        let shouldUpdate = false;
        mutations.forEach(function(mutation) {
            if (mutation.addedNodes.length > 0) {
                shouldUpdate = true;
            }
        });
        if (shouldUpdate) {
            // Small delay to ensure new elements are fully rendered
            setTimeout(initTimezoneConversion, 100);
        }
    });
    
    observer.observe(document.body, {
        childList: true,
        subtree: true
    });
}

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { convertToLocalTime, initTimezoneConversion };
}

