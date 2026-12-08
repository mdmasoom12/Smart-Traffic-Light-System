# Project Presentation — Smart Traffic Light Management System

Suggested 8–10 slide structure for a B.Tech project presentation.

1. **Title** — Smart Traffic Light Management System; student, department, institute and guide details (fill in your verified details).
2. **Problem** — Fixed-time signals may not reflect changing traffic demand.
3. **Objectives** — Vehicle detection, lane-wise demand estimation, adaptive timing simulation and visual output.
4. **Technology Stack** — Python, YOLOv8, OpenCV, NumPy.
5. **System Architecture** — Video input → YOLO detection → lane assignment → rolling demand → signal controller → annotated video/JSON.
6. **Working Methodology** — Explain frame processing, supported vehicle classes, equal-width lane regions and green-time formula.
7. **Demonstration and Observations** — Show the generated annotated video and report the observed cumulative detection events (Lane 1: 6, Lane 2: 41, Lane 3: 6, Lane 4: 0). Clearly label these as frame-level detection events, not unique vehicles.
8. **Testing** — Summarize the five unit tests and what they cover.
9. **Limitations and Future Scope** — Tracking, calibrated lane polygons, pedestrian/emergency handling, measured evaluation and fail-safe design.
10. **Conclusion / Q&A** — Academic prototype demonstrating a video-based adaptive signal simulation.

Do not add invented accuracy, waiting-time reduction, cost savings, deployment claims, student details or institutional details. Add only values that you have measured or can verify.
