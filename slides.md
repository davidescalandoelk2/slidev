---
background: https://imgs.search.brave.com/vhHyEWucOsLI9AV0eOpsWNZ12vOqHpqqxXEPCuMLt4I/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly90My5m/dGNkbi5uZXQvanBn/LzE1LzU5LzQ4LzI0/LzM2MF9GXzE1NTk0/ODI0NTdfRkJwV1k2/RXZzUWJ4STFiQjZs/OWdkQzhwR2c3alpx/TVguanBn
backgroundSize: cover
backgroundPosition: center
---


# White Hat — Hacking Ético
**Introducción a la ciberseguridad defensiva**  
Presentadores: jonathan david perez cruz y jonathan ortega bautista

---

## ¿Qué es un White Hat?
Persona que usa técnicas de hacking con permiso y con fines defensivos: busca vulnerabilidades para corregirlas antes de que las exploten.

Puntos clave

- Actúa siempre con autorización escrita.
- Hace pentests, escaneos y revisiones de código.
- Reporta vulnerabilidades de forma responsable.
- Diferencia: white hat = defensa; black hat = ataque.
<img src="https://i.redd.it/95hwxa93jrqa1.gif" alt="GIF animado" style="width:400px; border-radius:10px;" />

---

## Tipos de pruebas
- **Pentesting** (prueba de penetración)
- **Red Teaming** (simulaciones avanzadas)
- **Bug bounty** (programas de recompensas)
- **Auditoría de código** y revisión de configuración
- **Ingeniería social** (con autorización)
- **Pruebas Móviles** / IoT / Cloud / Wi-Fi



<img src="https://media.tenor.com/rD0hG1nAfm8AAAAM/typing-code.gif" alt="typing code GIF" style="width: 400px; border-radius:8px;" />

---

## Ciclo del hacking ético
1. **Reconocimiento** (recolección de información)  
2. **Escaneo** (mapear puertos y servicios)  
3. **Enumeración** (detallar usuarios/configs)  
4. **Explotación** (pruebas controladas)  
5. **Post-explotación** (impacto y persistencia)  
6. **Reporte** (hallazgos y recomendaciones)

---

## Herramientas comunes
- **Nmap** — escaneo de puertos y servicios.
- **Nikto / Dirbuster / Gobuster** — discovery web.
- **Burp Suite / OWASP ZAP** — proxy y testing web.
- **Wireshark** — análisis de tráfico.
- **Metasploit** — explotación (usar con extremo cuidado).
- **sqlmap** — inyección SQL automatizada.
- **John / Hashcat** — cracking de hashes.
<div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 10px;">

  <img src="https://ciberseguridad.art/storage/2024/04/nmap.jpg" alt="nmap" style="width:200px; height:auto;"/>
  <img src="https://cybermentor.net/wp-content/uploads/2025/06/Nikto-Guia-Escaner-Vulnerabilidades-Web.jpg" alt="nikto" style="width:200px; height:auto;"/>
  <img src="https://albertoestrada.es/wp-content/uploads/2023/02/burp-suite-logo.png" alt="burp suite" style="width:200px; height:auto;"/>
  <img src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR_0dlcaZEEIzkUrxIkJ5xNeIY4meaYSpckVg&s" alt="herramienta" style="width:200px; height:auto;"/>

</div>
---

## Marco legal y ética
- Siempre **documentar permisos** por escrito.  
- Respetar **alcance** y **no dañar** sistemas productivos.  
- Informar vulnerabilidades con **responsible disclosure**.  
- Trabajar con normas: **ISO 27001**, **NIST**, y políticas internas.

---

## Buenas prácticas al reportar
- Descripción clara del hallazgo.  
- Evidencia reproducible (pasos y comandos).  
- Evaluación de impacto (confidencialidad, integridad, disponibilidad).  
- Recomendaciones técnicas y prioridad (alta/media/baja).

---

## Mini-caso (ejemplo)
- Objetivo: app web interna  
- Hallazgo: inyección SQL en endpoint `/search`  
- Impacto: extracción de 2 tablas con datos sensibles  
- Recomendación: usar consultas parametrizadas + WAF
<img src="https://i.makeagif.com/media/8-26-2021/D7IB5N.gif" alt="animated GIF" style="width:600px; border-radius:8px;" />



---

## Recursos para aprender
- OWASP Top 10  
- TryHackMe / Hack The Box (entornos prácticos)  
- MDN + documentación de herramientas  
- Cursos de pentesting y certificados: OSCP, eJPT

---

## Conclusión
- White hats **protegen** infraestructuras y usuarios.  
- Ética y permisos son **prioridad**.  
- Practica en entornos controlados y documenta todo.
<img src="https://media.tenor.com/5fXOP8eurtkAAAAM/mr-robot.gif" alt="GIF Mr. Robot" style="width: 600px; border-radius:10px;" />

---