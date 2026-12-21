Feature: Fleet data and document search
  The API reads from PostgreSQL and searches the text of the Philips PDFs.

  Scenario: List devices from the database
    When I call GET "/devices?limit=3"
    Then the response status is 200
    And the response has at most 3 devices

  Scenario: Answer the example question from the assignment
    When I call GET "/devices/model-count?model_name=IntelliVue MX40"
    Then the response status is 200
    And the total devices equals the sum of the hospital counts
    When I call GET "/tickets/by-department?model_name=IntelliVue MX40"
    Then the response status is 200

  Scenario: Search the document chunks
    When I call GET "/search?keyword=battery"
    Then the response status is 200
    And at least one result is returned

  Scenario: An unknown device is refused
    When I call GET "/devices/00000000-0000-0000-0000-000000000000"
    Then the response status is 404