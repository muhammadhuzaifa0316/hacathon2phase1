---

description: "Task list template for feature implementation"
---

# Tasks: Console Todo Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan in src/
- [X] T002 [P] Create src/models/ directory
- [X] T003 [P] Create src/services/ directory
- [X] T004 [P] Create src/repositories/ directory
- [X] T005 [P] Create src/cli/ directory
- [X] T006 Create requirements.txt with minimal dependencies
- [X] T007 Create README.md with project overview

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T008 Create Todo domain model in src/models/todo.py
- [X] T009 [P] Create TodoRepository in src/repositories/todo_repository.py
- [X] T010 [P] Create TodoService in src/services/todo_service.py
- [X] T011 Create unique ID generator utility in src/lib/id_generator.py
- [X] T012 Create input validation utilities in src/lib/validation.py
- [X] T013 Create error handling utilities in src/lib/errors.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Todo Item (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo items to their list

**Independent Test**: The user can successfully add a new todo item with a unique ID, title, and initial status of incomplete. The system confirms the addition and displays the new item in the list.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T014 [P] [US1] Create contract test for adding todo in tests/contract/test_add_todo.py
- [ ] T015 [P] [US1] Create integration test for add todo user journey in tests/integration/test_add_todo_journey.py

### Implementation for User Story 1

- [X] T016 [P] [US1] Implement Todo model with id, title, and completed attributes in src/models/todo.py
- [X] T017 [US1] Implement add_todo method in TodoService in src/services/todo_service.py
- [X] T018 [US1] Implement add_todo functionality in TodoRepository in src/repositories/todo_repository.py
- [X] T019 [US1] Implement CLI add todo command in src/cli/main.py
- [X] T020 [US1] Add validation for todo title in src/lib/validation.py
- [X] T021 [US1] Add error handling for invalid input in src/lib/errors.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Todo Items (Priority: P2)

**Goal**: Allow users to view all their todo items with IDs, titles, and completion statuses

**Independent Test**: The user can view all existing todo items with their IDs, titles, and completion statuses displayed in a clear, readable format.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T022 [P] [US2] Create contract test for viewing todos in tests/contract/test_view_todos.py
- [ ] T023 [P] [US2] Create integration test for view todos user journey in tests/integration/test_view_todos_journey.py

### Implementation for User Story 2

- [X] T024 [P] [US2] Implement get_all_todos method in TodoService in src/services/todo_service.py
- [X] T025 [US2] Implement get_all_todos functionality in TodoRepository in src/repositories/todo_repository.py
- [X] T026 [US2] Implement CLI view todos command in src/cli/main.py
- [X] T027 [US2] Add formatting utilities for displaying todos in src/lib/formatting.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Todo Item (Priority: P3)

**Goal**: Allow users to update the title of existing todo items

**Independent Test**: The user can select an existing todo item and update its properties (title) successfully.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T028 [P] [US3] Create contract test for updating todo in tests/contract/test_update_todo.py
- [ ] T029 [P] [US3] Create integration test for update todo user journey in tests/integration/test_update_todo_journey.py

### Implementation for User Story 3

- [X] T030 [P] [US3] Implement update_todo method in TodoService in src/services/todo_service.py
- [X] T031 [US3] Implement update_todo functionality in TodoRepository in src/repositories/todo_repository.py
- [X] T032 [US3] Implement CLI update todo command in src/cli/main.py
- [X] T033 [US3] Add validation for updated todo title in src/lib/validation.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Mark Todo as Completed (Priority: P3)

**Goal**: Allow users to mark todo items as completed or mark completed items as incomplete

**Independent Test**: The user can select a todo item and change its status from incomplete to completed or vice versa.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T034 [P] [US4] Create contract test for marking todo complete in tests/contract/test_mark_complete.py
- [ ] T035 [P] [US4] Create integration test for mark complete user journey in tests/integration/test_mark_complete_journey.py

### Implementation for User Story 4

- [X] T036 [P] [US4] Implement mark_complete method in TodoService in src/services/todo_service.py
- [X] T037 [P] [US4] Implement mark_incomplete method in TodoService in src/services/todo_service.py
- [X] T038 [US4] Implement mark complete/incomplete functionality in TodoRepository in src/repositories/todo_repository.py
- [X] T039 [US4] Implement CLI mark complete command in src/cli/main.py
- [X] T040 [US4] Implement CLI mark incomplete command in src/cli/main.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Todo Item (Priority: P4)

**Goal**: Allow users to delete todo items from their list

**Independent Test**: The user can select a todo item and remove it from the list permanently.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T041 [P] [US5] Create contract test for deleting todo in tests/contract/test_delete_todo.py
- [ ] T042 [P] [US5] Create integration test for delete todo user journey in tests/integration/test_delete_todo_journey.py

### Implementation for User Story 5

- [X] T043 [P] [US5] Implement delete_todo method in TodoService in src/services/todo_service.py
- [X] T044 [US5] Implement delete_todo functionality in TodoRepository in src/repositories/todo_repository.py
- [X] T045 [US5] Implement CLI delete todo command in src/cli/main.py
- [X] T046 [US5] Add confirmation prompt for deletion in src/cli/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T047 [P] Add comprehensive error handling and user feedback in src/cli/main.py
- [X] T048 [P] Add input validation for all user inputs in src/lib/validation.py
- [X] T049 [P] Add graceful handling of edge cases in src/lib/errors.py
- [X] T050 [P] Add documentation to all modules and functions
- [X] T051 [P] Add logging capabilities for debugging
- [X] T052 [P] Add comprehensive README with usage instructions
- [X] T053 [P] Run quickstart.md validation to ensure accuracy

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 5 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Create contract test for adding todo in tests/contract/test_add_todo.py"
Task: "Create integration test for add todo user journey in tests/integration/test_add_todo_journey.py"

# Launch all models for User Story 1 together:
Task: "Implement Todo model with id, title, and completed attributes in src/models/todo.py"
Task: "Implement add_todo method in TodoService in src/services/todo_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence