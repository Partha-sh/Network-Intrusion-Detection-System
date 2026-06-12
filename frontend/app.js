const form = document.getElementById('nids-form');
const resultBox = document.getElementById('result');

const parseValue = (value, type) => {
  if (type === 'int') {
    return parseInt(value, 10) || 0;
  }
  if (type === 'float') {
    return parseFloat(value) || 0.0;
  }
  return value.trim();
};

const buildPayload = () => {
  const payload = {};
  const fields = form.querySelectorAll('[name]');

  fields.forEach((field) => {
    const type = field.dataset.type || 'text';
    payload[field.name] = parseValue(field.value, type);
  });

  return payload;
};

const showResult = (message, isError = false) => {
  resultBox.innerHTML = `<p class="${isError ? 'hint' : ''}">${message}</p>`;
  if (isError) {
    resultBox.style.borderColor = '#c27b5c';
    resultBox.style.color = '#6b3421';
  } else {
    resultBox.style.borderColor = '#8a6d4c';
    resultBox.style.color = '#2f2319';
  }
};

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  showResult('Running analysis…');

  const data = buildPayload();

  try {
    const response = await fetch('/predict', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(data),
    });

    if (!response.ok) {
      throw new Error(`Server error: ${response.status}`);
    }

    const result = await response.json();
    showResult(`Prediction: ${result.prediction}\nAttack probability: ${result.attack_probability}\nThreshold: ${result.threshold}`);
  } catch (error) {
    showResult(`Unable to run prediction. ${error.message}`, true);
  }
});
