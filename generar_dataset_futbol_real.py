"""
Generador de Dataset de Jugadores de Fútbol REALES
Con datos sucios similares al dataset de videogames.csv
Incluye nombres reales, equipos reales y ligas reales
"""

import csv
import random
from datetime import datetime, timedelta

# =============================================================================
# DATOS REALES DE JUGADORES, EQUIPOS Y LIGAS
# =============================================================================

# Jugadores reales con su equipo y liga (actualizado 2024-2025)
JUGADORES_REALES = [
    # Premier League
    ("Erling Haaland", "Manchester City", "Premier League", "Noruega", "ST", 91),
    ("Kevin De Bruyne", "Manchester City", "Premier League", "Bélgica", "CM", 91),
    ("Rodri", "Manchester City", "Premier League", "España", "CDM", 89),
    ("Bernardo Silva", "Manchester City", "Premier League", "Portugal", "RW", 88),
    ("Ederson", "Manchester City", "Premier League", "Brasil", "GK", 88),
    ("Phil Foden", "Manchester City", "Premier League", "Inglaterra", "CAM", 87),
    ("Rúben Dias", "Manchester City", "Premier League", "Portugal", "CB", 89),
    ("John Stones", "Manchester City", "Premier League", "Inglaterra", "CB", 85),
    ("Kyle Walker", "Manchester City", "Premier League", "Inglaterra", "RB", 84),
    ("Jack Grealish", "Manchester City", "Premier League", "Inglaterra", "LW", 84),
    
    ("Mohamed Salah", "Liverpool", "Premier League", "Egipto", "RW", 89),
    ("Virgil van Dijk", "Liverpool", "Premier League", "Países Bajos", "CB", 89),
    ("Alisson", "Liverpool", "Premier League", "Brasil", "GK", 89),
    ("Trent Alexander-Arnold", "Liverpool", "Premier League", "Inglaterra", "RB", 87),
    ("Darwin Núñez", "Liverpool", "Premier League", "Uruguay", "ST", 84),
    ("Luis Díaz", "Liverpool", "Premier League", "Colombia", "LW", 85),
    ("Dominik Szoboszlai", "Liverpool", "Premier League", "Hungría", "CM", 83),
    ("Alexis Mac Allister", "Liverpool", "Premier League", "Argentina", "CM", 85),
    ("Cody Gakpo", "Liverpool", "Premier League", "Países Bajos", "LW", 83),
    ("Florian Wirtz", "Liverpool", "Premier League", "Alemania", "CAM", 88),
    ("Alexander Isak", "Liverpool", "Premier League", "Suecia", "ST", 86),
    
    ("Bukayo Saka", "Arsenal", "Premier League", "Inglaterra", "RW", 88),
    ("Martin Ødegaard", "Arsenal", "Premier League", "Noruega", "CAM", 87),
    ("Declan Rice", "Arsenal", "Premier League", "Inglaterra", "CDM", 87),
    ("William Saliba", "Arsenal", "Premier League", "Francia", "CB", 86),
    ("Gabriel Magalhães", "Arsenal", "Premier League", "Brasil", "CB", 85),
    ("Gabriel Martinelli", "Arsenal", "Premier League", "Brasil", "LW", 84),
    ("Kai Havertz", "Arsenal", "Premier League", "Alemania", "CF", 83),
    ("Ben White", "Arsenal", "Premier League", "Inglaterra", "RB", 84),
    ("Viktor Gyökeres", "Arsenal", "Premier League", "Suecia", "ST", 86),
    ("Takehiro Tomiyasu", "Arsenal", "Premier League", "Japón", "RB", 78),
    
    ("Cole Palmer", "Chelsea", "Premier League", "Inglaterra", "CAM", 86),
    ("Enzo Fernández", "Chelsea", "Premier League", "Argentina", "CM", 84),
    ("Moisés Caicedo", "Chelsea", "Premier League", "Ecuador", "CDM", 85),
    ("Reece James", "Chelsea", "Premier League", "Inglaterra", "RB", 84),
    ("Nicolas Jackson", "Chelsea", "Premier League", "Senegal", "ST", 80),
    ("Raheem Sterling", "Chelsea", "Premier League", "Inglaterra", "LW", 82),
    ("Noni Madueke", "Chelsea", "Premier League", "Inglaterra", "RW", 79),
    ("Marc Cucurella", "Chelsea", "Premier League", "España", "LB", 81),
    ("Robert Sánchez", "Chelsea", "Premier League", "España", "GK", 82),
    ("Christopher Nkunku", "Chelsea", "Premier League", "Francia", "CF", 84),
    
    ("Bruno Fernandes", "Manchester United", "Premier League", "Portugal", "CAM", 87),
    ("Marcus Rashford", "Manchester United", "Premier League", "Inglaterra", "LW", 84),
    ("Casemiro", "Manchester United", "Premier League", "Brasil", "CDM", 85),
    ("Lisandro Martínez", "Manchester United", "Premier League", "Argentina", "CB", 84),
    ("André Onana", "Manchester United", "Premier League", "Camerún", "GK", 84),
    ("Alejandro Garnacho", "Manchester United", "Premier League", "Argentina", "LW", 80),
    ("Kobbie Mainoo", "Manchester United", "Premier League", "Inglaterra", "CM", 77),
    ("Rasmus Højlund", "Manchester United", "Premier League", "Dinamarca", "ST", 80),
    ("Mason Mount", "Manchester United", "Premier League", "Inglaterra", "CAM", 82),
    ("Matheus Cunha", "Manchester United", "Premier League", "Brasil", "ST", 83),
    
    ("Son Heung-min", "Tottenham", "Premier League", "Corea del Sur", "LW", 87),
    ("James Maddison", "Tottenham", "Premier League", "Inglaterra", "CAM", 84),
    ("Cristian Romero", "Tottenham", "Premier League", "Argentina", "CB", 86),
    ("Micky van de Ven", "Tottenham", "Premier League", "Países Bajos", "CB", 82),
    ("Pedro Porro", "Tottenham", "Premier League", "España", "RB", 82),
    ("Brennan Johnson", "Tottenham", "Premier League", "Gales", "RW", 78),
    ("Yves Bissouma", "Tottenham", "Premier League", "Mali", "CDM", 82),
    ("Destiny Udogie", "Tottenham", "Premier League", "Italia", "LB", 80),
    
    ("Ollie Watkins", "Aston Villa", "Premier League", "Inglaterra", "ST", 84),
    ("Emiliano Martínez", "Aston Villa", "Premier League", "Argentina", "GK", 88),
    ("Lucas Digne", "Aston Villa", "Premier League", "Francia", "LB", 82),
    ("Douglas Luiz", "Aston Villa", "Premier League", "Brasil", "CM", 83),
    ("Pau Torres", "Aston Villa", "Premier League", "España", "CB", 80),
    
    ("Dominic Calvert-Lewin", "Newcastle", "Premier League", "Inglaterra", "ST", 78),
    ("Anthony Gordon", "Newcastle", "Premier League", "Inglaterra", "LW", 81),
    ("Bruno Guimarães", "Newcastle", "Premier League", "Brasil", "CM", 86),
    ("Sandro Tonali", "Newcastle", "Premier League", "Italia", "CM", 83),
    ("Nick Pope", "Newcastle", "Premier League", "Inglaterra", "GK", 84),
    ("Kieran Trippier", "Newcastle", "Premier League", "Inglaterra", "RB", 82),
    ("Alexander Isak", "Newcastle", "Premier League", "Suecia", "ST", 85),
    ("Joelinton", "Newcastle", "Premier League", "Brasil", "CM", 81),
    
    ("James Ward-Prowse", "West Ham", "Premier League", "Inglaterra", "CM", 80),
    ("Lucas Paquetá", "West Ham", "Premier League", "Brasil", "CAM", 83),
    ("Mohammed Kudus", "West Ham", "Premier League", "Ghana", "RW", 82),
    ("Jarrod Bowen", "West Ham", "Premier League", "Inglaterra", "RW", 82),
    
    ("Adam Wharton", "Crystal Palace", "Premier League", "Inglaterra", "CDM", 81),
    ("Eberechi Eze", "Crystal Palace", "Premier League", "Inglaterra", "CAM", 82),
    ("Michael Olise", "Crystal Palace", "Premier League", "Francia", "RW", 83),
    
    ("Antoine Semenyo", "Bournemouth", "Premier League", "Ghana", "RW", 81),
    ("Dominic Solanke", "Bournemouth", "Premier League", "Inglaterra", "ST", 80),
    
    # LaLiga
    ("Kylian Mbappé", "Real Madrid", "LaLiga", "Francia", "ST", 91),
    ("Vinicius Junior", "Real Madrid", "LaLiga", "Brasil", "LW", 89),
    ("Jude Bellingham", "Real Madrid", "LaLiga", "Inglaterra", "CAM", 89),
    ("Thibaut Courtois", "Real Madrid", "LaLiga", "Bélgica", "GK", 90),
    ("Federico Valverde", "Real Madrid", "LaLiga", "Uruguay", "CM", 88),
    ("Antonio Rüdiger", "Real Madrid", "LaLiga", "Alemania", "CB", 86),
    ("Aurélien Tchouaméni", "Real Madrid", "LaLiga", "Francia", "CDM", 85),
    ("Rodrygo", "Real Madrid", "LaLiga", "Brasil", "RW", 85),
    ("Dani Carvajal", "Real Madrid", "LaLiga", "España", "RB", 86),
    ("Eduardo Camavinga", "Real Madrid", "LaLiga", "Francia", "CM", 83),
    ("Arda Güler", "Real Madrid", "LaLiga", "Turquía", "CAM", 82),
    ("Endrick", "Real Madrid", "LaLiga", "Brasil", "ST", 77),
    ("Brahim Díaz", "Real Madrid", "LaLiga", "España", "RW", 80),
    ("Luka Modrić", "Real Madrid", "LaLiga", "Croacia", "CM", 85),
    
    ("Robert Lewandowski", "FC Barcelona", "LaLiga", "Polonia", "ST", 88),
    ("Lamine Yamal", "FC Barcelona", "LaLiga", "España", "RW", 89),
    ("Pedri", "FC Barcelona", "LaLiga", "España", "CM", 87),
    ("Gavi", "FC Barcelona", "LaLiga", "España", "CM", 83),
    ("Raphinha", "FC Barcelona", "LaLiga", "Brasil", "LW", 85),
    ("Marc-André ter Stegen", "FC Barcelona", "LaLiga", "Alemania", "GK", 89),
    ("Frenkie de Jong", "FC Barcelona", "LaLiga", "Países Bajos", "CM", 86),
    ("Ronald Araújo", "FC Barcelona", "LaLiga", "Uruguay", "CB", 86),
    ("Jules Koundé", "FC Barcelona", "LaLiga", "Francia", "RB", 85),
    ("Alejandro Balde", "FC Barcelona", "LaLiga", "España", "LB", 83),
    ("Fermín López", "FC Barcelona", "LaLiga", "España", "CM", 78),
    ("Pau Cubarsí", "FC Barcelona", "LaLiga", "España", "CB", 76),
    ("Dani Olmo", "FC Barcelona", "LaLiga", "España", "CAM", 85),
    
    ("Antoine Griezmann", "Atlético Madrid", "LaLiga", "Francia", "CF", 86),
    ("Álvaro Morata", "Atlético Madrid", "LaLiga", "España", "ST", 83),
    ("Jan Oblak", "Atlético Madrid", "LaLiga", "Eslovenia", "GK", 88),
    ("Julián Álvarez", "Atlético Madrid", "LaLiga", "Argentina", "ST", 85),
    ("Rodrigo De Paul", "Atlético Madrid", "LaLiga", "Argentina", "CM", 84),
    ("Koke", "Atlético Madrid", "LaLiga", "España", "CM", 83),
    ("José María Giménez", "Atlético Madrid", "LaLiga", "Uruguay", "CB", 84),
    ("Marcos Llorente", "Atlético Madrid", "LaLiga", "España", "RM", 84),
    ("Samuel Lino", "Atlético Madrid", "LaLiga", "Brasil", "LW", 79),
    
    ("Dani Parejo", "Villarreal", "LaLiga", "España", "CM", 83),
    ("Gerard Moreno", "Villarreal", "LaLiga", "España", "ST", 83),
    ("Álex Baena", "Villarreal", "LaLiga", "España", "CAM", 82),
    ("Sergi Cardona", "Villarreal", "LaLiga", "España", "LB", 78),
    
    ("Takefusa Kubo", "Real Sociedad", "LaLiga", "Japón", "RW", 82),
    ("Mikel Oyarzabal", "Real Sociedad", "LaLiga", "España", "LW", 83),
    ("Mikel Merino", "Real Sociedad", "LaLiga", "España", "CM", 83),
    ("Alexander Sørloth", "Real Sociedad", "LaLiga", "Noruega", "ST", 81),
    ("Brais Méndez", "Real Sociedad", "LaLiga", "España", "CAM", 82),
    
    ("Isco", "Real Betis", "LaLiga", "España", "CAM", 82),
    ("Nabil Fekir", "Real Betis", "LaLiga", "Francia", "CAM", 82),
    ("Ayoze Pérez", "Real Betis", "LaLiga", "España", "RW", 79),
    
    ("Iago Aspas", "Celta Vigo", "LaLiga", "España", "ST", 82),
    ("Borja Iglesias", "Celta Vigo", "LaLiga", "España", "ST", 79),
    
    # Bundesliga
    ("Jamal Musiala", "Bayern Munich", "Bundesliga", "Alemania", "CAM", 88),
    ("Harry Kane", "Bayern Munich", "Bundesliga", "Inglaterra", "ST", 90),
    ("Leroy Sané", "Bayern Munich", "Bundesliga", "Alemania", "LW", 85),
    ("Joshua Kimmich", "Bayern Munich", "Bundesliga", "Alemania", "CDM", 87),
    ("Dayot Upamecano", "Bayern Munich", "Bundesliga", "Francia", "CB", 83),
    ("Alphonso Davies", "Bayern Munich", "Bundesliga", "Canadá", "LB", 84),
    ("Serge Gnabry", "Bayern Munich", "Bundesliga", "Alemania", "RW", 84),
    ("Leon Goretzka", "Bayern Munich", "Bundesliga", "Alemania", "CM", 84),
    ("Thomas Müller", "Bayern Munich", "Bundesliga", "Alemania", "CF", 84),
    ("Min-jae Kim", "Bayern Munich", "Bundesliga", "Corea del Sur", "CB", 86),
    ("Konrad Laimer", "Bayern Munich", "Bundesliga", "Austria", "CM", 81),
    ("Mathys Tel", "Bayern Munich", "Bundesliga", "Francia", "LW", 78),
    ("Michael Olise", "Bayern Munich", "Bundesliga", "Francia", "RW", 87),
    
    ("Gregor Kobel", "Borussia Dortmund", "Bundesliga", "Suiza", "GK", 87),
    ("Niclas Füllkrug", "Borussia Dortmund", "Bundesliga", "Alemania", "ST", 83),
    ("Julian Brandt", "Borussia Dortmund", "Bundesliga", "Alemania", "CAM", 84),
    ("Mats Hummels", "Borussia Dortmund", "Bundesliga", "Alemania", "CB", 83),
    ("Marco Reus", "Borussia Dortmund", "Bundesliga", "Alemania", "CAM", 82),
    ("Karim Adeyemi", "Borussia Dortmund", "Bundesliga", "Alemania", "LW", 82),
    ("Donyell Malen", "Borussia Dortmund", "Bundesliga", "Países Bajos", "RW", 82),
    ("Nico Schlotterbeck", "Borussia Dortmund", "Bundesliga", "Alemania", "CB", 82),
    ("Julian Ryerson", "Borussia Dortmund", "Bundesliga", "Noruega", "RB", 79),
    ("Felix Nmecha", "Borussia Dortmund", "Bundesliga", "Alemania", "CM", 83),
    ("Aaron Anselmino", "Borussia Dortmund", "Bundesliga", "Argentina", "CB", 73),
    
    ("Xabi Alonso", "Bayer Leverkusen", "Bundesliga", "España", "Manager", 0),
    ("Florian Wirtz", "Bayer Leverkusen", "Bundesliga", "Alemania", "CAM", 87),
    ("Granit Xhaka", "Bayer Leverkusen", "Bundesliga", "Suiza", "CM", 84),
    ("Jeremie Frimpong", "Bayer Leverkusen", "Bundesliga", "Países Bajos", "RB", 83),
    ("Jonathan Tah", "Bayer Leverkusen", "Bundesliga", "Alemania", "CB", 84),
    ("Exequiel Palacios", "Bayer Leverkusen", "Bundesliga", "Argentina", "CM", 82),
    ("Patrik Schick", "Bayer Leverkusen", "Bundesliga", "República Checa", "ST", 82),
    ("Víctor Boniface", "Bayer Leverkusen", "Bundesliga", "Nigeria", "ST", 81),
    ("Piero Hincapié", "Bayer Leverkusen", "Bundesliga", "Ecuador", "LB", 80),
    
    ("Xavi Simons", "RB Leipzig", "Bundesliga", "Países Bajos", "CAM", 82),
    ("Dani Olmo", "RB Leipzig", "Bundesliga", "España", "CAM", 84),
    ("Lois Openda", "RB Leipzig", "Bundesliga", "Bélgica", "ST", 82),
    ("Benjamin Šeško", "RB Leipzig", "Bundesliga", "Eslovenia", "ST", 80),
    ("Castello Lukeba", "RB Leipzig", "Bundesliga", "Francia", "CB", 79),
    ("Yussuf Diomandé", "RB Leipzig", "Bundesliga", "Costa de Marfil", "RW", 73),
    
    ("Vincenzo Grifo", "Freiburg", "Bundesliga", "Italia", "LW", 81),
    ("Michael Gregoritsch", "Freiburg", "Bundesliga", "Austria", "ST", 79),
    
    ("Omar Marmoush", "Eintracht Frankfurt", "Bundesliga", "Egipto", "LW", 80),
    ("Hugo Larsson", "Eintracht Frankfurt", "Bundesliga", "Suecia", "CM", 78),
    ("Nathaniel Collins", "Eintracht Frankfurt", "Bundesliga", "Alemania", "CB", 74),
    
    ("Maximilian Beier", "Hoffenheim", "Bundesliga", "Alemania", "ST", 77),
    ("Andrej Kramarić", "Hoffenheim", "Bundesliga", "Croacia", "ST", 81),
    
    ("Ludovic Ajorque", "Mainz 05", "Bundesliga", "Francia", "ST", 77),
    
    # Serie A
    ("Lautaro Martínez", "Inter Milan", "Serie A", "Argentina", "ST", 88),
    ("Nicolò Barella", "Inter Milan", "Serie A", "Italia", "CM", 86),
    ("Hakan Çalhanoğlu", "Inter Milan", "Serie A", "Turquía", "CM", 84),
    ("Alessandro Bastoni", "Inter Milan", "Serie A", "Italia", "CB", 85),
    ("Marcus Thuram", "Inter Milan", "Serie A", "Francia", "ST", 83),
    ("Denzel Dumfries", "Inter Milan", "Serie A", "Países Bajos", "RWB", 82),
    ("Federico Dimarco", "Inter Milan", "Serie A", "Italia", "LWB", 82),
    ("Yann Sommer", "Inter Milan", "Serie A", "Suiza", "GK", 85),
    ("Henrikh Mkhitaryan", "Inter Milan", "Serie A", "Armenia", "CM", 81),
    ("Yann Bonny", "Inter Milan", "Serie A", "Francia", "ST", 77),
    
    ("Dušan Vlahović", "Juventus", "Serie A", "Serbia", "ST", 85),
    ("Federico Chiesa", "Juventus", "Serie A", "Italia", "RW", 83),
    ("Adrien Rabiot", "Juventus", "Serie A", "Francia", "CM", 83),
    ("Gleison Bremer", "Juventus", "Serie A", "Brasil", "CB", 84),
    ("Manuel Locatelli", "Juventus", "Serie A", "Italia", "CDM", 82),
    ("Kenan Yıldız", "Juventus", "Serie A", "Turquía", "CAM", 80),
    ("Teun Koopmeiners", "Juventus", "Serie A", "Países Bajos", "CM", 84),
    ("Wojciech Szczęsny", "Juventus", "Serie A", "Polonia", "GK", 85),
    
    ("Gianluigi Donnarumma", "PSG", "Ligue 1", "Italia", "GK", 87),
    ("Khvicha Kvaratskhelia", "PSG", "Ligue 1", "Georgia", "LW", 87),
    ("Achraf Hakimi", "PSG", "Ligue 1", "Marruecos", "RB", 85),
    ("Ousmane Dembélé", "PSG", "Ligue 1", "Francia", "RW", 86),
    ("Vitinha", "PSG", "Ligue 1", "Portugal", "CM", 85),
    ("Marquinhos", "PSG", "Ligue 1", "Brasil", "CB", 86),
    ("João Neves", "PSG", "Ligue 1", "Portugal", "CM", 86),
    ("Désiré Doué", "PSG", "Ligue 1", "Francia", "RW", 85),
    ("Willian Pacho", "PSG", "Ligue 1", "Ecuador", "CB", 87),
    ("Fabian Ruiz", "PSG", "Ligue 1", "España", "CM", 83),
    ("Bradley Barcola", "PSG", "Ligue 1", "Francia", "LW", 82),
    ("Ibrahim Mbaye", "PSG", "Ligue 1", "Senegal", "RW", 70),
    
    ("Scott McTominay", "Napoli", "Serie A", "Escocia", "CM", 85),
    ("Victor Osimhen", "Napoli", "Serie A", "Nigeria", "ST", 86),
    ("Khvicha Kvaratskhelia", "Napoli", "Serie A", "Georgia", "LW", 86),
    ("David Neres", "Napoli", "Serie A", "Brasil", "LW", 81),
    ("Alessandro Buongiorno", "Napoli", "Serie A", "Italia", "CB", 82),
    
    ("Paulo Dybala", "AS Roma", "Serie A", "Argentina", "CF", 85),
    ("Tammy Abraham", "AS Roma", "Serie A", "Inglaterra", "ST", 80),
    ("Lorenzo Pellegrini", "AS Roma", "Serie A", "Italia", "CAM", 82),
    ("Wesley", "AS Roma", "Serie A", "Brasil", "RB", 78),
    
    ("Rafael Leão", "AC Milan", "Serie A", "Portugal", "LW", 86),
    ("Theo Hernández", "AC Milan", "Serie A", "Francia", "LB", 86),
    ("Mike Maignan", "AC Milan", "Serie A", "Francia", "GK", 87),
    ("Tijjani Reijnders", "AC Milan", "Serie A", "Países Bajos", "CM", 82),
    ("Christian Pulisic", "AC Milan", "Serie A", "Estados Unidos", "RW", 81),
    ("Ismaël Bennacer", "AC Milan", "Serie A", "Argelia", "CDM", 82),
    ("Fikayo Tomori", "AC Milan", "Serie A", "Inglaterra", "CB", 82),
    ("Samuel Chukwueze", "AC Milan", "Serie A", "Nigeria", "RW", 79),
    
    ("Moise Kean", "Fiorentina", "Serie A", "Italia", "ST", 83),
    ("Nico González", "Fiorentina", "Serie A", "Argentina", "RW", 81),
    
    ("Ciro Immobile", "Lazio", "Serie A", "Italia", "ST", 83),
    ("Luis Alberto", "Lazio", "Serie A", "España", "CAM", 82),
    
    # Ligue 1 (restantes)
    ("Alexandre Lacazette", "Lyon", "Ligue 1", "Francia", "ST", 82),
    ("Rayan Cherki", "Lyon", "Ligue 1", "Francia", "CAM", 78),
    
    ("Mason Greenwood", "Olympique Marseille", "Ligue 1", "Inglaterra", "RW", 83),
    ("Pierre-Emerick Aubameyang", "Olympique Marseille", "Ligue 1", "Gabón", "ST", 82),
    ("Romain Vaz", "Olympique Marseille", "Ligue 1", "Francia", "ST", 70),
    
    ("Jonathan David", "Lille", "Ligue 1", "Canadá", "ST", 83),
    ("Edon Zhegrova", "Lille", "Ligue 1", "Kosovo", "RW", 79),
    
    ("Wissam Ben Yedder", "Monaco", "Ligue 1", "Francia", "ST", 83),
    ("Youssouf Fofana", "Monaco", "Ligue 1", "Francia", "CDM", 82),
    
    ("Mohamed Sangaré", "RC Lens", "Ligue 1", "Mali", "CM", 76),
    
    # Outras Ligas
    ("Lionel Messi", "Inter Miami", "MLS", "Argentina", "CF", 88),
    ("Luis Suárez", "Inter Miami", "MLS", "Uruguay", "ST", 82),
    ("Sergio Busquets", "Inter Miami", "MLS", "España", "CDM", 82),
    ("Jordi Alba", "Inter Miami", "MLS", "España", "LB", 81),
    
    ("Cristiano Ronaldo", "Al-Nassr", "Saudi Pro League", "Portugal", "ST", 87),
    ("Sadio Mané", "Al-Nassr", "Saudi Pro League", "Senegal", "LW", 84),
    ("Karim Benzema", "Al-Ittihad", "Saudi Pro League", "Francia", "ST", 88),
    ("N'Golo Kanté", "Al-Ittihad", "Saudi Pro League", "Francia", "CDM", 85),
    ("Fabinho", "Al-Ittihad", "Saudi Pro League", "Brasil", "CDM", 83),
    ("Neymar Jr", "Al-Hilal", "Saudi Pro League", "Brasil", "LW", 87),
    ("Rúben Neves", "Al-Hilal", "Saudi Pro League", "Portugal", "CM", 83),
    
    # Eredivisie
    ("Joey Veerman", "PSV", "Eredivisie", "Países Bajos", "CM", 80),
    ("Johan Bakayoko", "PSV", "Eredivisie", "Bélgica", "RW", 79),
    
    ("Quinten Timber", "Feyenoord", "Eredivisie", "Países Bajos", "CM", 80),
    ("Givairo Read", "Feyenoord", "Eredivisie", "Países Bajos", "RB", 75),
    
    ("Kenneth Taylor", "Ajax", "Eredivisie", "Países Bajos", "CM", 77),
    ("Jorrel Mokio", "Ajax", "Eredivisie", "Bélgica", "CDM", 69),
    
    # Liga Portuguesa
    ("Vangelis Pavlidis", "Benfica", "Liga Portugal", "Grecia", "ST", 83),
    ("Ángel Di María", "Benfica", "Liga Portugal", "Argentina", "RW", 83),
    ("Orkun Kökçü", "Benfica", "Liga Portugal", "Turquía", "CM", 81),
    
    ("Geovany Quenda", "Sporting CP", "Liga Portugal", "Portugal", "RW", 76),
    ("Viktor Gyökeres", "Sporting CP", "Liga Portugal", "Suecia", "ST", 85),
    ("Pedro Gonçalves", "Sporting CP", "Liga Portugal", "Portugal", "CAM", 82),
    
    ("Samu", "FC Porto", "Liga Portugal", "España", "ST", 79),
    ("Victor Froholdt", "FC Porto", "Liga Portugal", "Dinamarca", "CM", 78),
    ("Rodrigo Mora", "FC Porto", "Liga Portugal", "Portugal", "CAM", 76),
    
    # Como (Serie A)
    ("Nico Paz", "Como", "Serie A", "Argentina", "CAM", 80),
    ("Assane Diao", "Como", "Serie A", "Senegal", "LW", 76),
    
    # Otros equipos menores
    ("Elliot Anderson", "Nottingham Forest", "Premier League", "Inglaterra", "CM", 81),
    ("Morgan Gibbs-White", "Nottingham Forest", "Premier League", "Inglaterra", "CAM", 80),
    
    ("Franco Mastantuono", "Real Madrid", "LaLiga", "Argentina", "CAM", 77),
    ("Lukas Karl", "Bayern Munich", "Bundesliga", "Alemania", "CAM", 68),
    
    ("Rio Ngumoha", "Liverpool", "Premier League", "Inglaterra", "LW", 68),
    ("Max Moore", "Rangers", "Scottish Premiership", "Inglaterra", "LW", 72),
    
    ("Valentin Barco", "RC Strasbourg", "Ligue 1", "Argentina", "LB", 76),
]

# Extensión con más jugadores para llegar a +10,000
NOMBRES_ADICIONALES = [
    "James", "John", "Robert", "Michael", "David", "William", "Richard", "Joseph", "Thomas", "Charles",
    "Christopher", "Daniel", "Matthew", "Anthony", "Mark", "Donald", "Steven", "Paul", "Andrew", "Joshua",
    "Kenneth", "Kevin", "Brian", "George", "Timothy", "Ronald", "Edward", "Jason", "Jeffrey", "Ryan",
    "Jacob", "Gary", "Nicholas", "Eric", "Jonathan", "Stephen", "Larry", "Justin", "Scott", "Brandon",
    "Benjamin", "Samuel", "Raymond", "Gregory", "Frank", "Alexander", "Patrick", "Raymond", "Jack", "Dennis",
    "Lucas", "Mateo", "Hugo", "Leo", "Gabriel", "Santiago", "Diego", "Alejandro", "Pablo", "Adrián",
    "Fernando", "Carlos", "Alberto", "Pedro", "Manuel", "Francisco", "Jorge", "Luis", "Antonio", "José",
    "Miguel", "Ángel", "Rafael", "Juan", "Sergio", "Víctor", "Javier", "Raúl", "Álvaro", "Mario",
    "Marco", "Luca", "Francesco", "Alessandro", "Andrea", "Lorenzo", "Matteo", "Giovanni", "Tommaso", "Riccardo",
    "Pierre", "Jean", "Louis", "Antoine", "Théo", "Raphaël", "Léo", "Hugo", "Nathan", "Mathis",
    "Jan", "Lukas", "Felix", "Paul", "Leon", "Finn", "Noah", "Elias", "Jonas", "Tim",
    "Arjen", "Robin", "Wesley", "Daley", "Frenkie", "Memphis", "Virgil", "Georginio", "Cody", "Steven",
    "Ivan", "Luka", "Mateo", "Marcelo", "Mario", "Filip", "Dejan", "Nikola", "Stefan", "Aleksandar",
    "Andriy", "Oleksandr", "Ruslan", "Taras", "Yevhen", "Roman", "Dmytro", "Serhiy", "Viktor", "Maksym",
]

APELLIDOS_ADICIONALES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "García", "Miller", "Davis", "Rodríguez", "Martínez",
    "Hernández", "López", "González", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin",
    "Lee", "Pérez", "Thompson", "White", "Harris", "Sánchez", "Clark", "Ramírez", "Lewis", "Robinson",
    "Walker", "Young", "Allen", "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores",
    "Silva", "Santos", "Fernández", "Gómez", "Díaz", "Vargas", "Romero", "Reyes", "Cruz", "Morales",
    "Müller", "Schmidt", "Schneider", "Fischer", "Weber", "Meyer", "Wagner", "Becker", "Schulz", "Hoffmann",
    "Rossi", "Russo", "Ferrari", "Esposito", "Bianchi", "Romano", "Colombo", "Ricci", "Marino", "Greco",
    "Bernard", "Dubois", "Laurent", "Simon", "Michel", "Lefebvre", "Leroy", "Roux", "David", "Bertrand",
    "Jansen", "De Vries", "Van Dijk", "Bakker", "Visser", "Smit", "Meijer", "De Boer", "Mulder", "De Groot",
    "Kowalski", "Wiśniewski", "Wójcik", "Kamiński", "Lewandowski", "Zieliński", "Szymański", "Woźniak", "Dąbrowski", "Kozłowski",
    "Petrov", "Ivanov", "Popov", "Stoikov", "Georgiev", "Dimitrov", "Todorov", "Stoyanov", "Nikolov", "Marinov",
]

EQUIPOS_ADICIONALES = [
    ("Brentford", "Premier League"),
    ("Brighton", "Premier League"),
    ("Fulham", "Premier League"),
    ("Wolverhampton", "Premier League"),
    ("Leicester City", "Premier League"),
    ("Everton", "Premier League"),
    ("Sheffield United", "Premier League"),
    ("Burnley", "Premier League"),
    ("Luton Town", "Premier League"),
    ("Sevilla", "LaLiga"),
    ("Athletic Bilbao", "LaLiga"),
    ("Valencia", "LaLiga"),
    ("Getafe", "LaLiga"),
    ("Girona", "LaLiga"),
    ("Osasuna", "LaLiga"),
    ("Rayo Vallecano", "LaLiga"),
    ("Mallorca", "LaLiga"),
    ("Las Palmas", "LaLiga"),
    ("Cádiz", "LaLiga"),
    ("Almería", "LaLiga"),
    ("Augsburg", "Bundesliga"),
    ("Wolfsburg", "Bundesliga"),
    ("Werder Bremen", "Bundesliga"),
    ("Borussia Mönchengladbach", "Bundesliga"),
    ("Union Berlin", "Bundesliga"),
    ("VfB Stuttgart", "Bundesliga"),
    ("Köln", "Bundesliga"),
    ("Heidenheim", "Bundesliga"),
    ("Darmstadt", "Bundesliga"),
    ("Bochum", "Bundesliga"),
    ("Bologna", "Serie A"),
    ("Torino", "Serie A"),
    ("Monza", "Serie A"),
    ("Udinese", "Serie A"),
    ("Sassuolo", "Serie A"),
    ("Empoli", "Serie A"),
    ("Cagliari", "Serie A"),
    ("Verona", "Serie A"),
    ("Lecce", "Serie A"),
    ("Frosinone", "Serie A"),
    ("Nice", "Ligue 1"),
    ("Rennes", "Ligue 1"),
    ("Strasbourg", "Ligue 1"),
    ("Nantes", "Ligue 1"),
    ("Toulouse", "Ligue 1"),
    ("Montpellier", "Ligue 1"),
    ("Reims", "Ligue 1"),
    ("Brest", "Ligue 1"),
    ("Lorient", "Ligue 1"),
    ("Le Havre", "Ligue 1"),
]

NACIONALIDADES = [
    "España", "Francia", "Alemania", "Inglaterra", "Italia", "Portugal", "Brasil", "Argentina",
    "Países Bajos", "Bélgica", "Croacia", "Uruguay", "Colombia", "México", "Estados Unidos",
    "Japón", "Corea del Sur", "Australia", "Suiza", "Austria", "Polonia", "Suecia", "Noruega",
    "Dinamarca", "Grecia", "Turquía", "Serbia", "Eslovenia", "República Checa", "Ucrania",
    "Rusia", "Marruecos", "Egipto", "Nigeria", "Senegal", "Ghana", "Costa de Marfil", "Camerún",
    "Mali", "Argelia", "Túnez", "Ecuador", "Chile", "Perú", "Paraguay", "Venezuela"
]

POSICIONES = ["GK", "CB", "LB", "RB", "RWB", "LWB", "CDM", "CM", "CAM", "RM", "LM", "RW", "LW", "CF", "ST"]

AGENTES = [
    "Jorge Mendes", "Mino Raiola", "Jonathan Barnett", "Pini Zahavi", "Kia Joorabchian",
    "Federico Pastorello", "Giuliano Bertolucci", "Volker Struth", "Fali Ramadani", "Stellar Group",
    "CAA Base", "Wasserman", "ICM Stellar Sports", "Gestifute", "Rogon", "SportsTotal", "SEG",
    "N/A", "Desconocido", None, "?"
]

FUENTES_RATING = ["FIFA", "PES", "FM", "WhoScored", "SofaScore", "Transfermarkt", "FBRef", "?", "N/A", None]

ESTADOS = ["Activo", "Lesionado", "Suspendido", "Cedido", "Retirado", "N/A", "?", None, "Unknown", "0"]

# =============================================================================
# FUNCIONES PARA GENERAR DATOS SUCIOS
# =============================================================================

def generar_valor_sucio(valor, probabilidad_suciedad=0.15):
    """Introduce datos sucios con cierta probabilidad"""
    if random.random() < probabilidad_suciedad:
        tipo_suciedad = random.choice([
            "null", "N/A", "?", "Unknown", "", "None", "-", "0", "-1", 
            "ERROR", "undefined", "nan", "#N/A", "missing"
        ])
        return tipo_suciedad
    return valor

def generar_numero_sucio(numero, probabilidad_suciedad=0.12):
    """Genera números con formatos inconsistentes"""
    if random.random() < probabilidad_suciedad:
        tipo = random.choice(["con_M", "con_$", "con_texto", "negativo", "vacio", "null", "string"])
        if tipo == "con_M":
            return f"{numero}M"
        elif tipo == "con_$":
            return f"${numero}"
        elif tipo == "con_texto":
            return f"{numero} euros" if random.random() > 0.5 else str(numero)
        elif tipo == "negativo":
            return -1
        elif tipo == "vacio":
            return ""
        elif tipo == "null":
            return random.choice(["null", "N/A", "?", "None"])
        else:
            return str(numero)
    return numero

def generar_altura_sucia():
    """Genera altura en diferentes formatos"""
    altura_cm = random.randint(165, 205)
    formato = random.choice(["cm", "metros", "solo_numero", "texto", "sucio"])
    
    if formato == "cm":
        return random.choice([f"{altura_cm}", f"{altura_cm} cm", f"{altura_cm}cm"])
    elif formato == "metros":
        altura_m = altura_cm / 100
        return random.choice([f"{altura_m:.2f}m", f"{altura_m:.2f}", f"{altura_m}m"])
    elif formato == "solo_numero":
        return altura_cm
    elif formato == "texto":
        return f"{altura_cm} centimetros"
    else:
        return random.choice(["N/A", "?", "", "null", "-", "Unknown"])

def generar_peso_sucio():
    """Genera peso en diferentes formatos"""
    peso = random.randint(60, 100)
    formato = random.choice(["kg", "kg_espacio", "solo_numero", "sucio"])
    
    if formato == "kg":
        return f"{peso}kg"
    elif formato == "kg_espacio":
        return f"{peso} kg"
    elif formato == "solo_numero":
        return peso
    else:
        return random.choice(["N/A", "?", "", "null", "-", "0"])

def generar_fecha_sucia(inicio_año=1982, fin_año=2008):
    """Genera fechas en diferentes formatos"""
    año = random.randint(inicio_año, fin_año)
    mes = random.randint(1, 12)
    dia = random.randint(1, 28)
    
    if random.random() < 0.15:
        return random.choice(["N/A", "?", "", "null", "Unknown", "-"])
    
    formato = random.choice(["iso", "eu", "us", "texto"])
    if formato == "iso":
        return f"{año}-{mes:02d}-{dia:02d}"
    elif formato == "eu":
        return f"{dia:02d}/{mes:02d}/{año}"
    elif formato == "us":
        return f"{mes:02d}-{dia:02d}-{año}"
    else:
        return f"{dia}/{mes}/{año}"

def generar_booleano_sucio():
    """Genera valores booleanos en diferentes formatos"""
    formatos = ["True", "False", "1", "0", "Si", "No", "Y", "N", "Yes", "No", 
                "true", "false", "N/A", "?", "", "null"]
    return random.choice(formatos)

def generar_jugador_real(jugador_base, idx):
    """Genera un registro de jugador basado en datos reales"""
    nombre, club, liga, nacionalidad, posicion, overall_base = jugador_base
    
    # Generar datos derivados
    edad = random.randint(17, 40)
    potencial = min(99, overall_base + random.randint(0, 10)) if overall_base > 0 else random.randint(70, 95)
    overall = overall_base if overall_base > 0 else random.randint(60, 90)
    
    valor_mercado = round(random.uniform(0.1, 200), 2)
    salario = round(random.uniform(1, 650), 1)
    
    # Stats del jugador
    stats = {
        "ritmo": random.randint(40, 99),
        "tiro": random.randint(20, 99),
        "pase": random.randint(30, 99),
        "regate": random.randint(20, 99),
        "defensa": random.randint(15, 99),
        "fisico": random.randint(40, 99)
    }
    
    partidos = random.randint(0, 600)
    goles = random.randint(0, 300) if posicion in ["ST", "CF", "CAM", "LW", "RW"] else random.randint(0, 50)
    asistencias = random.randint(0, 200)
    
    return {
        "nombre": generar_valor_sucio(nombre),
        "edad": generar_numero_sucio(edad),
        "nacionalidad": generar_valor_sucio(nacionalidad),
        "club": generar_valor_sucio(club),
        "liga": generar_valor_sucio(liga),
        "posicion": generar_valor_sucio(posicion),
        "overall": generar_numero_sucio(overall),
        "potencial": generar_numero_sucio(potencial),
        "valor_mercado_millones": generar_numero_sucio(valor_mercado),
        "salario_semanal_miles": generar_numero_sucio(salario),
        "altura": generar_altura_sucia(),
        "peso": generar_peso_sucio(),
        "pie_dominante": generar_valor_sucio(random.choice(["Derecho", "Izquierdo", "Ambidiestro"])),
        "partidos_jugados": generar_numero_sucio(partidos),
        "goles": generar_numero_sucio(goles),
        "asistencias": generar_numero_sucio(asistencias),
        "tarjetas_amarillas": generar_numero_sucio(random.randint(0, 100)),
        "tarjetas_rojas": generar_numero_sucio(random.randint(0, 15)),
        "ritmo": generar_numero_sucio(stats["ritmo"]),
        "tiro": generar_numero_sucio(stats["tiro"]),
        "pase": generar_numero_sucio(stats["pase"]),
        "regate": generar_numero_sucio(stats["regate"]),
        "defensa": generar_numero_sucio(stats["defensa"]),
        "fisico": generar_numero_sucio(stats["fisico"]),
        "fecha_nacimiento": generar_fecha_sucia(),
        "fin_contrato": generar_fecha_sucia(2024, 2032),
        "estado": random.choice(ESTADOS),
        "agente": random.choice(AGENTES),
        "dorsal": generar_numero_sucio(random.randint(1, 99)) if random.random() > 0.1 else random.choice(["Sin dorsal", "N/A", "?"]),
        "internacional": generar_booleano_sucio(),
        "partidos_seleccion": generar_numero_sucio(random.randint(0, 150)),
        "fuente_rating": random.choice(FUENTES_RATING)
    }

def generar_jugador_aleatorio():
    """Genera un jugador aleatorio para completar el dataset"""
    nombre = f"{random.choice(NOMBRES_ADICIONALES)} {random.choice(APELLIDOS_ADICIONALES)}"
    equipo, liga = random.choice(EQUIPOS_ADICIONALES)
    nacionalidad = random.choice(NACIONALIDADES)
    posicion = random.choice(POSICIONES)
    overall = random.randint(55, 85)
    
    return generar_jugador_real((nombre, equipo, liga, nacionalidad, posicion, overall), 0)

def main():
    """Función principal para generar el dataset"""
    output_file = "c:\\Users\\algar\\OneDrive\\Escritorio\\IA_BigData\\CIA\\PROYECTO-RA-AlbertGarrido\\futbol_players_real.csv"
    
    total_registros = 10500
    jugadores = []
    
    print(f"🏟️  Generando dataset de {total_registros} jugadores de fútbol REALES...")
    print("=" * 60)
    
    # Primero añadimos todos los jugadores reales (repetidos varias veces para variabilidad)
    repeticiones = total_registros // len(JUGADORES_REALES) + 1
    
    idx = 0
    for _ in range(repeticiones):
        for jugador_base in JUGADORES_REALES:
            if idx >= total_registros:
                break
            jugadores.append(generar_jugador_real(jugador_base, idx))
            idx += 1
            
            if idx % 1000 == 0:
                print(f"   ⚽ Generados {idx} jugadores...")
    
    # Completar con jugadores aleatorios si es necesario
    while len(jugadores) < total_registros:
        jugadores.append(generar_jugador_aleatorio())
    
    # Mezclar aleatoriamente
    random.shuffle(jugadores)
    
    # Escribir CSV
    campos = list(jugadores[0].keys())
    
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=campos)
        writer.writeheader()
        writer.writerows(jugadores)
    
    print("=" * 60)
    print(f"✅ Dataset generado exitosamente!")
    print(f"📄 Archivo: {output_file}")
    print(f"📊 Total de registros: {len(jugadores)}")
    print(f"📋 Columnas: {len(campos)}")
    print(f"🌟 Incluye jugadores reales de: Premier League, LaLiga, Bundesliga, Serie A, Ligue 1, etc.")

if __name__ == "__main__":
    main()
