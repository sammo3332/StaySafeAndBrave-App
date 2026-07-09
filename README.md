# Stay Safe and Brave (iOS App & Vapor Backend)

Dieses Repository enthält den Code für die App "Stay Safe and Brave", die im Rahmen einer Kooperation zwischen meinem Startup und der Hochschule Rhein-Waal (Mai - Juni 2025) entstanden ist.

## Meine Rolle im Projekt
Als Ideengeber und technischer Ansprechpartner für das studentische Entwickler-Team lagen meine Schwerpunkte auf der **Systemkonzeption und dem Requirements Engineering**:
* **Anforderungsanalyse:** Definition der funktionalen und nicht-funktionalen Anforderungen.
* **UI/UX Design:** Erstellung aller Mockups und User-Flows in Figma.
* **Systemarchitektur:** Entwurf des Datenbank-Schemas (PostgreSQL), der DTOs und der Backend-Routenstrukturen als Bauplan für die Implementierung.

*Die reine Code-Implementierung (Swift & Vapor) wurde anschließend von den Studierenden der HS Rhein-Waal auf Basis meiner Architektur-Diagramme und Vorgaben im Rahmen eines Praktikums umgesetzt.*

## Projekt-Dokumentation
Die von mir erstellten Architektur-Pläne und Figma-Mockups befinden sich im Ordner `/docs`.

## Lokales Ausführen (Development Setup)

### 1. Backend & Datenbank (Docker)
Das Backend (Swift Vapor) und die PostgreSQL-Datenbank sind containerisiert und können via Docker gestartet werden:
1. Terminal öffnen und in den Backend-Ordner navigieren: `cd BackEnd/SafeAndBrave`
2. Container starten: `docker-compose up -d`
3. Das Backend läuft nun lokal und ist mit der Datenbank verbunden.

### 2. Frontend (iOS App)
*Voraussetzung: macOS mit installiertem Xcode.*
1. In den Frontend-Ordner navigieren.
2. Die Datei `FrontEnd/StaySafeAndBrave/StaySafeAndBrave.xcodeproj` in Xcode öffnen.
3. Einen Simulator (z.B. iPhone 16 Pro) auswählen und das Projekt bauen (`Cmd + R`).