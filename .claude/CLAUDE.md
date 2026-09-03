# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Experiments with QHDOPT optimizer with a goal of tackling constraints via an exact penalty function. 

## Claude session bookkeeping

These bookkeeping files all live in the `.claude/` directory (paths below are relative to it):

- `CLAUDE.md`: this file, as an overview.
- `LOGBOOK.md`: a short summary of each session, with links to `plans/`.
- `plans/`: collects all detailed plans.
- `STATUS.md`: written at the end of each session to document the current state.

## Session bookkeeping protocol

- **Always at session start:** read `LOGBOOK.md` (historical decisions) and `STATUS.md` (current
  project state).
- **Always after a plan has been approved:** create a new `plans/PLAN-YYYY-MM-DD-ShortTitle.md` file
  and add an entry to `LOGBOOK.md` with a link to the plan.
- **Always at session end:** update `LOGBOOK.md` with a short summary of the session and replace
  `STATUS.md` with the new current (detailed) status.
