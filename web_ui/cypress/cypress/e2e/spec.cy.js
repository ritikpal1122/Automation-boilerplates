describe('homepage', () => {
  it('loads and shows title text', () => {
    cy.visit('/')
    cy.title().should('match', /Example/i)
    cy.get('h1').should('be.visible')
  })
})
