# OverTask Juniors v1.0.0

A desktop task management application built in Python using CustomTkinter.

## Version

1.0.0 — official release

## Features

- **Task management (CRUD):** create, edit, complete and delete tasks, organised by week and grouped into tabs for the active week.
- **Weekly overview:** inspect the weeks of the project, including total tasks, completed tasks, pending tasks and the weekly qualification score.
- **Profile information:** view the username, days since joining, total tasks recorded and the general average grade.
- **Profile settings:** edit the username from General Info with validation (non-empty, maximum 24 characters) and persist it automatically in `data.json`.
- **Theme engine:** four centralised themes —`ocean` (default), `dark_classic`, `light_classic` and `sand`— with live hot-reload when the theme is changed from General Info.
- **Local persistence:** tasks and profile settings are stored in local JSON files and loaded automatically on startup.
- **Keyboard support:** `Enter` opens the task creation flow from the task viewer, and opens Profile & Theme settings from General Info. Arrow keys navigate task and week tabs.

## Installation

### Requirements

- Python 3.15
- [uv](https://docs.astral.sh/uv/)

From the repository root:

```bash
uv sync
```

This installs the project dependencies using `pyproject.toml` and `uv.lock`.

## Running the application

From the repository root:

```bash
uv run python overtask-juniors/main.py
```

On first launch the application creates the data directory and the JSON files it needs:

- `overtask-juniors/data/data.json`
- `overtask-juniors/data/weekly_data.json`

Task data and profile/theme settings are persisted locally in those files.

## UI Design

The interface was designed in Figma prior to implementation.

## Preview

![OverTask Juniors UI](overtask-juniors/design/Design%20UI.png)

## Built With

- Python 3.15
- CustomTkinter
- uv
- Figma (UI design)

## Project Status

OverTask Juniors v1.0.0 is the official release of the desktop application. The core task workflow, weekly statistics, profile settings and theme system are implemented and persisted locally. Future work will focus on testing, packaging and additional usability improvements.

## Roadmap / Future Improvements

- Add automated tests and a distributable desktop build.
- Add task search, filtering and sorting.
- Expand the theme catalogue through `overtask-juniors/theme.py`.
- Improve accessibility and localisation.
- Add task and data import/export options.

## Development Notes & Learnings

Key takeaways from building this release:

- Designing a local save/load persistence system using JSON.
- Structuring a growing project into clean, maintainable modules.
- Centralising visual customisation through a reusable theme engine.
- Building task, week, profile and settings workflows with controller/view separation.
- Expanding technical and everyday English vocabulary.
