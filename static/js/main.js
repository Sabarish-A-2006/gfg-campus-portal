// GFG Campus Portal - Main JavaScript

document.addEventListener("DOMContentLoaded", function () {
  // Initialize tooltips and other features
  initializeUI();
  setupEventListeners();
});

/**
 * Initialize UI components
 */
function initializeUI() {
  // Add any necessary initialization logic here
  console.log("GFG Campus Portal loaded");
}

/**
 * Setup event listeners
 */
function setupEventListeners() {
  // Close alerts on close button click
  const closeButtons = document.querySelectorAll(".alert button");
  closeButtons.forEach((button) => {
    button.addEventListener("click", function () {
      this.parentElement.parentElement.style.display = "none";
    });
  });

  // Auto-dismiss alerts after 5 seconds
  const alerts = document.querySelectorAll(".alert");
  alerts.forEach((alert) => {
    setTimeout(() => {
      alert.style.display = "none";
    }, 5000);
  });

  // Setup dropdown toggles
  setupDropdowns();
}

/**
 * Setup dropdown functionality
 */
function setupDropdowns() {
  const notificationBtn = document.getElementById("notification-btn");
  const profileBtn = document.getElementById("profile-btn");
  const notificationDropdown = document.getElementById("notification-dropdown");
  const profileDropdown = document.getElementById("profile-dropdown");

  // Notification dropdown toggle
  if (notificationBtn && notificationDropdown) {
    notificationBtn.addEventListener("click", function (e) {
      e.stopPropagation();
      profileDropdown.classList.add("hidden");
      notificationDropdown.classList.toggle("hidden");
      loadNotifications();
    });
  }

  // Profile dropdown toggle
  if (profileBtn && profileDropdown) {
    profileBtn.addEventListener("click", function (e) {
      e.stopPropagation();
      notificationDropdown.classList.add("hidden");
      profileDropdown.classList.toggle("hidden");
    });
  }

  // Close dropdowns when clicking outside
  document.addEventListener("click", function () {
    notificationDropdown.classList.add("hidden");
    profileDropdown.classList.add("hidden");
  });

  // Prevent dropdowns from closing when clicking inside them
  [notificationDropdown, profileDropdown].forEach((dropdown) => {
    if (dropdown) {
      dropdown.addEventListener("click", function (e) {
        e.stopPropagation();
      });
    }
  });
}

/**
 * Load notifications
 */
async function loadNotifications() {
  const notificationList = document.getElementById("notification-list");
  const notificationBadge = document.getElementById("notification-badge");

  if (!notificationList) return;

  try {
    const response = await fetch("/student/notifications");
    const data = await response.json();

    const notifications = data.notifications || [];
    const unreadCount = data.unread_count || 0;

    if (notifications.length === 0) {
      notificationList.innerHTML = `
                <div class="p-4 text-center text-gray-400">
                    <i class="fas fa-bell-slash text-3xl mb-2"></i>
                    <p>No new notifications</p>
                </div>
            `;
      notificationBadge.classList.add("hidden");
      return;
    }

    notificationList.innerHTML = notifications
      .map((notification) => {
        const timeAgo = getTimeAgo(notification.created_at);
        return `
                <div class="p-4 border-b border-gray-700 hover:bg-gray-700 transition ${!notification.is_read ? "bg-blue-900/20" : ""}" onclick="markAsRead(${notification.id})">
                    <div class="flex justify-between items-start">
                        <div class="flex-1 cursor-pointer">
                            <h4 class="text-sm font-semibold text-white">${notification.title}</h4>
                            <p class="text-sm text-gray-300 mt-1">${notification.message}</p>
                            <p class="text-xs text-gray-500 mt-2">${timeAgo}</p>
                        </div>
                        ${!notification.is_read ? '<div class="w-2 h-2 bg-blue-500 rounded-full mt-2"></div>' : ""}
                    </div>
                </div>
            `;
      })
      .join("");

    // Update badge
    if (unreadCount > 0) {
      notificationBadge.textContent = unreadCount > 9 ? "9+" : unreadCount;
      notificationBadge.classList.remove("hidden");
    } else {
      notificationBadge.classList.add("hidden");
    }
  } catch (error) {
    console.error("Error loading notifications:", error);
    notificationList.innerHTML = `
            <div class="p-4 text-center text-gray-400">
                <i class="fas fa-exclamation-triangle text-3xl mb-2"></i>
                <p>Error loading notifications</p>
            </div>
        `;
  }
}

/**
 * Mark notification as read
 */
async function markAsRead(notificationId) {
  try {
    await fetch(`/student/notifications/${notificationId}/read`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
    });
    // Reload notifications to update the UI
    loadNotifications();
  } catch (error) {
    console.error("Error marking notification as read:", error);
  }
}

/**
 * Get time ago string
 */
function getTimeAgo(dateString) {
  const now = new Date();
  const date = new Date(dateString);
  const diffInSeconds = Math.floor((now - date) / 1000);

  if (diffInSeconds < 60) return "Just now";
  if (diffInSeconds < 3600)
    return `${Math.floor(diffInSeconds / 60)} minutes ago`;
  if (diffInSeconds < 86400)
    return `${Math.floor(diffInSeconds / 3600)} hours ago`;
  if (diffInSeconds < 604800)
    return `${Math.floor(diffInSeconds / 86400)} days ago`;

  return date.toLocaleDateString();
}

/**
 * Show toast notification
 */
function showToast(message, type = "info") {
  const toast = document.createElement("div");
  toast.className = `fixed top-4 right-4 px-6 py-3 rounded-lg text-white ${
    type === "success"
      ? "bg-green-500"
      : type === "error"
        ? "bg-red-500"
        : "bg-blue-500"
  } shadow-lg z-50`;
  toast.textContent = message;

  document.body.appendChild(toast);

  setTimeout(() => {
    toast.remove();
  }, 3000);
}

/**
 * Format date
 */
function formatDate(dateString) {
  const options = {
    year: "numeric",
    month: "short",
    day: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  };
  return new Date(dateString).toLocaleDateString("en-US", options);
}

/**
 * Fetch with error handling
 */
async function fetchJSON(url, options = {}) {
  try {
    const response = await fetch(url, options);
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    return await response.json();
  } catch (error) {
    console.error("Fetch error:", error);
    showToast("An error occurred", "error");
    throw error;
  }
}

/**
 * Register event handler
 */
function registerEvent(eventId) {
  const url = `/student/register/${eventId}`;
  fetch(url, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
  })
    .then((response) => response.json())
    .then((data) => {
      if (data.status === "success") {
        showToast("Successfully registered for event!", "success");
        setTimeout(() => location.reload(), 1000);
      } else {
        showToast(data.message || "Error registering for event", "error");
      }
    })
    .catch((error) => {
      console.error("Error:", error);
      showToast("Error registering for event", "error");
    });
}

/**
 * Unregister event handler
 */
function unregisterEvent(eventId) {
  if (confirm("Are you sure you want to unregister from this event?")) {
    const url = `/student/unregister/${eventId}`;
    fetch(url, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
    })
      .then((response) => response.json())
      .then((data) => {
        if (data.status === "success") {
          showToast("Successfully unregistered from event", "success");
          setTimeout(() => location.reload(), 1000);
        } else {
          showToast(data.message || "Error unregistering from event", "error");
        }
      })
      .catch((error) => {
        console.error("Error:", error);
        showToast("Error unregistering from event", "error");
      });
  }
}

/**
 * Validate email
 */
function validateEmail(email) {
  const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return regex.test(email);
}

/**
 * Toggle sidebar on mobile
 */
function toggleSidebar() {
  const sidebar = document.querySelector(".sidebar");
  if (sidebar) {
    sidebar.classList.toggle("active");
  }
}

/**
 * Chart initialization helper
 */
function initializeChart(canvasId, type, data, options = {}) {
  const ctx = document.getElementById(canvasId);
  if (ctx) {
    return new Chart(ctx, {
      type: type,
      data: data,
      options: {
        responsive: true,
        maintainAspectRatio: true,
        plugins: {
          legend: {
            labels: {
              color: "#d1d5db",
              font: {
                size: 12,
              },
            },
          },
        },
        scales: {
          y: {
            ticks: {
              color: "#9ca3af",
            },
            grid: {
              color: "#374151",
            },
          },
          x: {
            ticks: {
              color: "#9ca3af",
            },
            grid: {
              color: "#374151",
            },
          },
        },
        ...options,
      },
    });
  }
}

/**
 * Export data as CSV
 */
function exportToCSV(data, filename = "export.csv") {
  let csv = [];

  // Get headers
  const headers = Object.keys(data[0]);
  csv.push(headers.join(","));

  // Get rows
  data.forEach((row) => {
    const values = headers.map((header) => {
      const value = row[header];
      return typeof value === "string" && value.includes(",")
        ? `"${value}"`
        : value;
    });
    csv.push(values.join(","));
  });

  // Download file
  const csvContent = csv.join("\n");
  const blob = new Blob([csvContent], { type: "text/csv" });
  const url = window.URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = filename;
  link.click();
}

// Extend String prototype for capitalize
if (!String.prototype.capitalize) {
  String.prototype.capitalize = function () {
    return this.charAt(0).toUpperCase() + this.slice(1);
  };
}
