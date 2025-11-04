// Add common hooks and commands here
afterEach(function () {
  if (this.currentTest?.state === 'failed') {
    const name = this.currentTest.title.replace(/\s+/g, '_')
    cy.screenshot(name, { capture: 'runner' })
  }
})
