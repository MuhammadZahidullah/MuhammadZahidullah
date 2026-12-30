<a href="https://muhammadzahidullah.github.io">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/MuhammadZahidullah/MuhammadZahidullah/main/assets/hero-mobile.svg">
    <img src="https://raw.githubusercontent.com/MuhammadZahidullah/MuhammadZahidullah/main/assets/hero.svg" width="100%" alt="Muhammad Zahidullah, software engineer building Flutter and Firebase apps. The animation follows a HireNear booking from request to completion on the customer's and worker's phones.">
  </picture>
</a>

I design, build and ship mobile apps end to end: the Flutter interface, the Firebase backend, and the security rules between them. My marketplace app, HireNear, is live on Google Play. I'm now extending that work into full-stack web and AI engineering.

**[Portfolio](https://muhammadzahidullah.github.io)** &nbsp;&nbsp; **[LinkedIn](https://linkedin.com/in/muhammadzahidullah)** &nbsp;&nbsp; **[Email](mailto:kmuhammadzahidullah@gmail.com)**

Open to remote roles, relocation and freelance Flutter projects.

## HireNear

**[Live on Google Play](https://play.google.com/store/apps/details?id=com.hirenear.myapp)**

A marketplace where customers find and book local skilled workers such as electricians, plumbers and carpenters.

<p>
  <img src="https://raw.githubusercontent.com/MuhammadZahidullah/MuhammadZahidullah/main/assets/hirenear-home.webp" width="24%" alt="Home screen with search, service categories and popular workers">
  <img src="https://raw.githubusercontent.com/MuhammadZahidullah/MuhammadZahidullah/main/assets/hirenear-category.webp" width="24%" alt="Category screen with filters and worker cards">
  <img src="https://raw.githubusercontent.com/MuhammadZahidullah/MuhammadZahidullah/main/assets/hirenear-bookings.webp" width="24%" alt="Bookings screen with pending, completed and cancelled tabs">
  <img src="https://raw.githubusercontent.com/MuhammadZahidullah/MuhammadZahidullah/main/assets/hirenear-worker.webp" width="24%" alt="Worker dashboard with accepted jobs">
</p>

**The engineering decision:** customers and workers need different screens for the same job, so each booking is a single Cloud Firestore document that both sides read. There are no separate copies to keep in step.

[Read the case study](https://muhammadzahidullah.github.io/projects/hirenear/) or [see the code](https://github.com/MuhammadZahidullah/hire_near_fyp) of the later redesign, developed with Ashfaq Khan.

## Suffah Education

**In closed testing on Google Play**

<a href="https://muhammadzahidullah.github.io/projects/suffah-education/">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MuhammadZahidullah/MuhammadZahidullah/main/assets/suffah-dark-mobile.svg">
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/MuhammadZahidullah/MuhammadZahidullah/main/assets/suffah-light-mobile.svg">
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MuhammadZahidullah/MuhammadZahidullah/main/assets/suffah-dark.svg">
    <img src="https://raw.githubusercontent.com/MuhammadZahidullah/MuhammadZahidullah/main/assets/suffah-light.svg" width="100%" alt="Suffah Education, a madrasa management app in English, Urdu and Arabic. A teacher can open only the classes assigned to them.">
  </picture>
</a>

Attendance, exams, fees and lesson progress for several institutions in one app, with separate access for super admins, institution admins, teachers and students.

**The engineering decision:** hiding a button doesn't protect student records. Firestore security rules check each user's role, institution and class on the server, so a teacher can only reach the classes assigned to them.

[Read the case study](https://muhammadzahidullah.github.io/projects/suffah-education/) or [see the code](https://github.com/MuhammadZahidullah/madrasa_sofa/tree/suffah-mvp-completion).

## What I work with

| | |
|:--|:--|
| **Mobile** | Flutter, Dart, Provider |
| **Backend** | Firebase Authentication, Cloud Firestore, Firestore security rules, Cloud Functions |
| **Practices** | Clean Architecture, REST APIs, Git and GitHub |
| **Foundations** | Python, C, C++, C# |
| **Learning now** | TypeScript, React, Next.js, Tailwind CSS, AI and LLM integration, cloud computing |

BS Software Engineering, University of Swat, Pakistan. I speak Pashto, Urdu and English.
