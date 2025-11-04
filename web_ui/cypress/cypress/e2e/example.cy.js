describe('Example Domain', () => {
  it('loads homepage and checks title', () => {
    cy.visit('/')
    cy.title().should('include', 'Example Domain')
  })
})


