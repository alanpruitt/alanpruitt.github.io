---
title: "What If I Didn't Automate the Publishing Pipeline? The SAR Standard for Web Observatories"
date: 2026-11-04
draft: false
summary: "An examination of how the Scalable, Auditable, Repeatable (SAR) framework transforms static site publishing into a friction-free, deterministic engineering pipeline."
tags: ["Curriculum-as-Code", "Architecture", "Observatory", "M1 Pipeline"]
---

## The Pattern
Manual publishing workflows inevitably drift into administrative friction. When static sites rely on ad-hoc stashes, untracked generated feeds (`llms-full.txt`, `sitemap.xml`), and manual template adjustments, every deployment risks merge conflicts, broken sitemaps, and compilation errors. Operating across distributed machines without a strict automation standard turns routine documentation updates into tedious troubleshooting loops.

## The Rule
To achieve true operational resilience, publishing infrastructure must adhere to the **SAR (Scalable, Auditable, and Repeatable)** framework—combining mobile-first Markdown, Hugo static site generation, and automated Python indexing that eliminates git divergence and cleans up build artifacts automatically.

## The Solve
By codifying the publishing pipeline into version-controlled automation and decoupling backend orchestration (`EXW-MASTER-LIBRARY`) from frontend delivery (`alanpruitt.github.io`), we remove human error from the build cycle. Dynamic partials handle institutional disclaimers conditionally based on essay metadata, while automated script execution ensures feeds and sitemaps are always fresh. The result is a pristine Git working tree and a publishing cadence that runs with machine-grade precision.

{{ partial "essay_disclaimer.html" . }}
