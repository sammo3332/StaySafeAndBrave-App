# Database Schema / Data Model

Dieses Dokument definiert das relationale Datenbank-Schema für die "Stay Safe & Brave" App. Diese Tabellenstruktur diente als strikte Vorgabe für die Implementierung der PostgreSQL-Datenbank durch das Entwicklungsteam.

## Table: `users`
| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | Integer | Primary key |
| `name` | Text | |
| `email` | Text | |
| `password` | Text | Hashed |
| `role` | Text | 'user' or 'mentor' |
| `created_at` | Timestamp | |

## Table: `mentors`
| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | Integer | Primary key |
| `user_id` | Integer | Foreign key to `users` |
| `city` | Text | |
| `bio` | Text | |
| `profile_picture` | Text | URL |
| `rating` | Float | |

## Table: `bookings`
| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | Integer | Primary key |
| `user_id` | Integer | Foreign key to `users` |
| `mentor_id` | Integer | Foreign key to `users` (Mentor) |
| `date` | Date | |
| `status` | Text | e.g. pending, accepted, rejected |

## Table: `reports`
| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | Integer | Primary key |
| `user_id` | Integer | Foreign key to `users` |
| `text` | Text | |
| `picture_url` | Text | URL |
| `created_at` | Timestamp | |

## Table: `packages`
| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | Integer | Primary key |
| `mentor_id` | Integer | Foreign key to `mentors` |
| `title` | Text | |
| `description` | Text | |
| `price` | Float | |

## Table: `faq`
| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | Integer | Primary key |
| `question` | Text | |
| `answer` | Text | |

## Table: `team`
| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | Integer | Primary key |
| `name` | Text | |
| `role` | Text | |
| `bio` | Text | |
| `picture_url` | Text | URL |
```eof

