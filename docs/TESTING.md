
# Final Testing Report

**Project:** Student Management System
**Framework:** Django

| # | Check | What I did | Pass/Fail | Notes |
|---|---|---|---|---|
| 1 | All URLs work | Tested sidebar/navbar links, application URLs and unknown object IDs. | PASS | Pages load correctly. Unknown IDs return 404. |
| 2 | CRUD operations | Created, viewed, edited and deleted students, departments, courses and enrollments. | PASS | CRUD operations, redirects and messages work. |
| 3 | ForeignKey relationships | Tested deleting departments with students, students with enrollments and courses with enrollments. | PASS | PROTECT/CASCADE behaviour handled according to model relationships. No crashes. |
| 4 | Forms validate invalid input | Tested empty forms, duplicate email, roll number and course code, future DOB, invalid phone, duplicate enrollment and inactive student enrollment. | PASS | Invalid submissions are rejected and field-level errors are displayed. |
| 5 | Profile image uploads | Created and edited students with JPG/PNG images, then edited without selecting a new image. | PASS | Images upload and display correctly. Existing images are retained when no new image is selected. |
| 6 | Static files load correctly | Ran collectstatic with DEBUG=False and checked application pages. Restored DEBUG=True afterward. | PASS | Static files are collected for WhiteNoise. Uploaded media displays correctly with DEBUG=True in the local development server. |
| 7 | Pagination handles invalid pages | Tested `?page=abc`, `?page=0` and `?page=999` on the course FBV and student CBV. | PASS | Course FBV loads the list for all three invalid values. Student CBV returns 404 for all three. No 500 errors. |
| 8 | Search and filters work together | Combined search text, department, active status and sorting; tested pagination. | PASS | Results are correct and filter parameters are preserved. |
| 9 | Delete requires confirmation | Tested deletion through the address bar (GET) and delete button (POST). | PASS | GET displays confirmation only. POST performs deletion. |
| 10 | No major console errors | Checked browser DevTools Console and runserver terminal while visiting application pages. | PASS | No application JavaScript errors or server tracebacks. Chrome DevTools generated an unrelated .well-known URL 404. |

## Final Management Commands

Run these commands before submission:

```bash
python manage.py check

python manage.py makemigrations --check --dry-run

python manage.py test
```

## Notes

- All completed tests above reflect the application's manual testing.
- Tailwind CSS displays a CDN production-use warning; it does not affect local functionality.
- Chrome DevTools may request a .well-known URL that returns 404; this does not affect the application.
- Uploaded media is served by the Django development server when DEBUG=True.
