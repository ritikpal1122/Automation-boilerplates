const { defineConfig } = require('cypress')

module.exports = defineConfig({
  video: true,
  screenshotsFolder: 'cypress/screenshots',
  videosFolder: 'cypress/videos',
  e2e: {
    baseUrl: process.env.BASE_URL || 'https://example.org',
    supportFile: 'cypress/support/e2e.js',
  },
})
