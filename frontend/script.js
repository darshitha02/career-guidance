const tabs = document.querySelectorAll('.tab-button');
const sections = document.querySelectorAll('.tab-content');
const authPanel = document.getElementById('auth-panel');
const appContent = document.getElementById('app-content');
const authMessage = document.getElementById('auth-message');
const logoutButton = document.getElementById('logout-button');

function activateTab(targetId) {
  tabs.forEach(btn => btn.classList.toggle('active', btn.dataset.target === targetId));
  sections.forEach(section => section.classList.toggle('active', section.id === targetId));
}

tabs.forEach(button => button.addEventListener('click', () => activateTab(button.dataset.target)));

function listFromInput(value) {
  return value
    .split(',')
    .map(item => item.trim())
    .filter(Boolean);
}

function showResult(elementId, html) {
  const el = document.getElementById(elementId);
  el.innerHTML = html;
}

function showError(elementId, message) {
  showResult(elementId, `<div class="error">${message}</div>`);
}

function getAuthToken() {
  return localStorage.getItem('access_token');
}

function setAuthState(token) {
  if (token) {
    localStorage.setItem('access_token', token);
    authPanel.style.display = 'none';
    appContent.style.display = 'block';
    logoutButton.style.display = 'inline-block';
    showResult('auth-message', '<p>Logged in successfully.</p>');
  } else {
    localStorage.removeItem('access_token');
    authPanel.style.display = 'block';
    appContent.style.display = 'none';
    logoutButton.style.display = 'none';
    showResult('auth-message', '<p>Please sign up or log in to continue.</p>');
  }
}

logoutButton.addEventListener('click', () => setAuthState(null));

setAuthState(getAuthToken());

async function postJson(endpoint, payload) {
  const headers = { 'Content-Type': 'application/json' };
  const token = getAuthToken();
  if (token) {
    headers.Authorization = `Bearer ${token}`;
  }
  const response = await fetch(endpoint, {
    method: 'POST',
    headers,
    body: JSON.stringify(payload),
  });
  if (!response.ok) {
    const errorData = await response.json().catch(() => null);
    const message = errorData?.detail || response.statusText;
    throw new Error(message || 'Request failed');
  }
  return response.json();
}

function renderList(title, items, badgeClass = 'badge-skill') {
  if (!items || items.length === 0) return '';
  return `
    <h4>${title}</h4>
    <div>${items.map(item => `<span class="${badgeClass}">${item}</span>`).join('')}</div>`;
}

function renderObject(data) {
  return Object.entries(data)
    .map(([key, value]) => {
      if (Array.isArray(value)) {
        return `<p><strong>${key}:</strong> ${value.join(', ')}</p>`;
      }
      return `<p><strong>${key}:</strong> ${value}</p>`;
    })
    .join('');
}

document.getElementById('signup-form').addEventListener('submit', async event => {
  event.preventDefault();
  const rawPhone = document.getElementById('signup-phone').value.trim();
  const phone = normalizePhone(rawPhone);
  if (!isValidPhone(rawPhone)) {
    showError('auth-message', 'Phone number must consist of exactly 10 digits. You can include spaces or dashes, e.g. 123-456-7890.');
    return;
  }

  const payload = {
    name: document.getElementById('signup-name').value.trim(),
    email: document.getElementById('signup-email').value.trim(),
    phone,
    password: document.getElementById('signup-password').value,
  };

  try {
    const data = await postJson('/auth/signup', payload);
    showResult('auth-message', `<p>${data.message}</p>`);
  } catch (err) {
    showError('auth-message', err.message);
  }
});

function normalizePhone(value) {
  return value.replace(/\D/g, '');
}

function isValidPhone(value) {
  const normalized = normalizePhone(value);
  return /^\d{10}$/.test(normalized);
}

document.getElementById('login-form').addEventListener('submit', async event => {
  event.preventDefault();
  const payload = {
    email: document.getElementById('login-email').value.trim(),
    password: document.getElementById('login-password').value,
  };

  try {
    const data = await postJson('/auth/login', payload);
    setAuthState(data.access_token);
  } catch (err) {
    showError('auth-message', err.message);
  }
});

const forgotPasswordToggle = document.getElementById('forgot-password-toggle');
const forgotPasswordPanel = document.getElementById('forgot-password-panel');
const verifyOtpForm = document.getElementById('verify-otp-form');
const resetPasswordForm = document.getElementById('reset-password-form');

function resetForgotPasswordFlow() {
  verifyOtpForm.style.display = 'none';
  resetPasswordForm.style.display = 'none';
  document.getElementById('verify-otp').value = '';
  document.getElementById('reset-password').value = '';
  showResult('forgot-password-result', '');
}

function closeForgotPasswordPanel() {
  forgotPasswordPanel.style.display = 'none';
  document.getElementById('forgot-email').value = '';
  resetForgotPasswordFlow();
}

forgotPasswordToggle.addEventListener('click', () => {
  const visible = forgotPasswordPanel.style.display !== 'none';
  if (visible) {
    closeForgotPasswordPanel();
  } else {
    forgotPasswordPanel.style.display = 'block';
    resetForgotPasswordFlow();
  }
});

document.getElementById('forgot-password-form').addEventListener('submit', async event => {
  event.preventDefault();
  const email = document.getElementById('forgot-email').value.trim();
  if (!email) {
    showError('forgot-password-result', 'Please enter your email.');
    return;
  }

  try {
    const data = await postJson('/auth/forgot-password', { email });
    showResult('forgot-password-result', `<p>${data.message}</p>`);
    verifyOtpForm.style.display = 'block';
    resetPasswordForm.style.display = 'none';
  } catch (err) {
    showError('forgot-password-result', err.message);
  }
});

document.getElementById('verify-otp-form').addEventListener('submit', async event => {
  event.preventDefault();
  const email = document.getElementById('forgot-email').value.trim();
  const otp = document.getElementById('verify-otp').value.trim();
  if (!otp) {
    showError('forgot-password-result', 'Please enter the OTP.');
    return;
  }

  try {
    const data = await postJson('/auth/verify-otp', { email, otp });
    showResult('forgot-password-result', `<p>${data.message}</p>`);
    resetPasswordForm.style.display = 'block';
  } catch (err) {
    showError('forgot-password-result', err.message);
  }
});

document.getElementById('reset-password-form').addEventListener('submit', async event => {
  event.preventDefault();
  const email = document.getElementById('forgot-email').value.trim();
  const newPassword = document.getElementById('reset-password').value;
  if (!newPassword) {
    showError('forgot-password-result', 'Please enter a new password.');
    return;
  }

  try {
    const data = await postJson('/auth/reset-password', { email, new_password: newPassword });
    showResult('forgot-password-result', `<p>${data.message}</p>`);
    setTimeout(closeForgotPasswordPanel, 1500);
  } catch (err) {
    showError('forgot-password-result', err.message);
  }
});

document.getElementById('career-form').addEventListener('submit', async event => {
  event.preventDefault();
  const skills = listFromInput(document.getElementById('career-skills').value);
  const interests = listFromInput(document.getElementById('career-interests').value);
  const academic = document.getElementById('career-academic').value.trim();
  const gpa = parseFloat(document.getElementById('career-gpa').value || 0);

  try {
    const data = await postJson('/predict-career', { skills, interests, academic, gpa });
    if (!data.predictions || data.predictions.length === 0) {
      showResult('career-result', '<p>No career predictions returned.</p>');
      return;
    }
    showResult('career-result', data.predictions.map(item => `
      <div class="card">
        <h4>${item.career}</h4>
        <p><strong>Score:</strong> ${item.score}</p>
        <p><strong>Salary range:</strong> ${item.salary_range}</p>
        <p><strong>Growth rate:</strong> ${item.growth_rate}</p>
        ${renderList('Skills', item.skills)}
      </div>
    `).join(''));
  } catch (err) {
    showError('career-result', err.message);
  }
});

document.getElementById('personality-form').addEventListener('submit', async event => {
  event.preventDefault();
  const personality_type = document.getElementById('personality-type').value.trim();
  if (!personality_type) {
    showError('personality-result', 'Please enter a personality type.');
    return;
  }
  try {
    const data = await postJson('/analyze-personality', { personality_type });
    showResult('personality-result', renderObject(data));
  } catch (err) {
    showError('personality-result', err.message);
  }
});

document.getElementById('roadmap-form').addEventListener('submit', async event => {
  event.preventDefault();
  const career = document.getElementById('roadmap-career').value.trim();
  if (!career) {
    showError('roadmap-result', 'Please enter a career.');
    return;
  }
  try {
    const data = await postJson('/career-roadmap', { career });
    showResult('roadmap-result', `<pre>${JSON.stringify(data, null, 2)}</pre>`);
  } catch (err) {
    showError('roadmap-result', err.message);
  }
});

document.getElementById('resume-form').addEventListener('submit', async event => {
  event.preventDefault();
  const resume_text = document.getElementById('resume-text').value.trim();
  if (!resume_text) {
    showError('resume-result', 'Please paste your resume text.');
    return;
  }
  try {
    const data = await postJson('/analyze-resume', { resume_text });
    showResult('resume-result', renderObject(data));
  } catch (err) {
    showError('resume-result', err.message);
  }
});

document.getElementById('skill-gap-form').addEventListener('submit', async event => {
  event.preventDefault();
  const current_skills = listFromInput(document.getElementById('skill-gap-skills').value);
  const target_career = document.getElementById('skill-gap-career').value.trim();
  if (!target_career) {
    showError('skill-gap-result', 'Please enter a target career.');
    return;
  }
  try {
    const data = await postJson('/skill-gap', { current_skills, target_career });
    showResult('skill-gap-result', renderObject(data));
  } catch (err) {
    showError('skill-gap-result', err.message);
  }
});

document.getElementById('mentor-form').addEventListener('submit', async event => {
  event.preventDefault();
  const question = document.getElementById('mentor-question').value.trim();
  if (!question) {
    showError('mentor-result', 'Please enter a question.');
    return;
  }
  try {
    const data = await postJson('/mentor', { question });
    showResult('mentor-result', renderObject(data));
  } catch (err) {
    showError('mentor-result', err.message);
  }
});

document.getElementById('profile-form').addEventListener('submit', async event => {
  event.preventDefault();
  const payload = {
    name: document.getElementById('profile-name').value.trim(),
    email: document.getElementById('profile-email').value.trim(),
    academic: document.getElementById('profile-academic').value.trim(),
    skills: listFromInput(document.getElementById('profile-skills').value),
    interests: listFromInput(document.getElementById('profile-interests').value),
    personality: document.getElementById('profile-personality').value.trim(),
  };
  try {
    const data = await postJson('/profiles', payload);
    showResult('profile-result', `<p>Profile saved successfully. ID: <strong>${data.id}</strong></p>`);
  } catch (err) {
    showError('profile-result', err.message);
  }
});

document.getElementById('profile-load-form').addEventListener('submit', async event => {
  event.preventDefault();
  const id = document.getElementById('profile-id').value.trim();
  if (!id) {
    showError('profile-result', 'Please enter a profile ID.');
    return;
  }
  try {
    const response = await fetch(`/profiles/${id}`);
    if (!response.ok) {
      const errorData = await response.json().catch(() => null);
      throw new Error(errorData?.detail || response.statusText || 'Unable to load profile');
    }
    const data = await response.json();
    showResult('profile-result', renderObject(data));
  } catch (err) {
    showError('profile-result', err.message);
  }
});
