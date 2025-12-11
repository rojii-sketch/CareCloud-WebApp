# 🏥 Taita Taveta Referral Hospital (TTRH) Management System

A comprehensive web-based Hospital Management System built with **Django** and **Bootstrap**. This application digitizes patient appointment bookings, streamlines doctor-patient communication, and provides an administrative dashboard for ICT staff.

## 🚀 Features

### 🔹 Public & Patient Module
* **Responsive Landing Page:** Modern UI based on the Medilab Bootstrap template, customized with TTRH branding (Teal/Green theme).
* **User Registration:** Patients can sign up for an account to access booking features.
* **Smart Appointment Booking:** * Auto-fills user details (Name, Email).
    * Select Department (Cardiology, Pediatrics, etc.) and specific Specialists.
    * Status tracking (Pending/Approved).

### 🔹 Staff Portals (Role-Based Access)
* **Secure Authentication:** Custom login system with a "Traffic Cop" router that directs users based on their role (Doctor vs. ICT).
* **Staff Hub:** A central landing page for hospital staff to access their specific workspaces.

### 👩‍⚕️ Doctor Dashboard
* **Personalized View:** Doctors only see appointments assigned specifically to them (Logic based on Last Name matching).
* **Workflow Management:** * View patient details and medical notes.
    * **Reply System:** Doctors can accept appointments, set times, and send replies directly to the patient.
    * Status updates (Pending ➝ Approved).

### 🖥️ ICT / Admin Dashboard
* **Command Center:** Visual counters for Total Appointments, Active Doctors, and System Health.
* **Audit Logs:** A master view of recent system activity.
* **Backend Access:** Quick link to the Django Admin panel for user management and password resets.

---

## 🛠️ Tech Stack

* **Backend:** Python 3.12, Django 5.x
* **Frontend:** HTML5, CSS3, JavaScript, Bootstrap 5
* **Database:** SQLite (Development)
* **Authentication:** Django Auth System (Groups & Permissions)

---
