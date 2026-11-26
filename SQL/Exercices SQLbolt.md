Exercice chap 1:
Trouvez le titre title de chaque film : SELECT title FROM movies;
Trouvez le titre director de chaque film : SELECT director FROM movies;
Trouvez le title et director de chaque film : SELECT title,director FROM movies;
Trouvez le title et year de chaque film : SELECT title,year FROM movies;
Trouvez all les informations sur chaque film : SELECT * FROM movies;

Exercice 2: 
Find the movie with a row id of 6 : SELECT * FROM movies WHERE id=6;
Find the movies released in the years between 2000 and 2010 : SELECT * FROM movies WHERE year BETWEEN 2000 AND 2010;
Find the movies not released in the years between 2000 and 2010 : SELECT * FROM movies WHERE year NOT BETWEEN 2000 AND 2010;
Find the first 5 Pixar movies and their release year : SELECT title,year FROM movies WHERE id <= 5;

Exercice 3: 
Find all the Toy Story movies : SELECT * FROM movies WHERE title LIKE "%Toy Story%";
Find all the movies directed by John Lasseter : SELECT * FROM movies WHERE director LIKE "John Lasseter";
Find all the movies (and director) not directed by John Lasseter : SELECT title,director FROM movies WHERE director NOT LIKE "John Lasseter";
Find all the WALL-* movies : SELECT * FROM movies WHERE title LIKE "WALL-_";

Exercice 4:
List all directors of Pixar movies (alphabetically), without duplicates : SELECT DISTINCT director FROM movies ORDER BY director ASC;
List the last four Pixar movies released (ordered from most recent to least) : SELECT title FROM movies ORDER BY year DESC LIMIT 4;
List the first five Pixar movies sorted alphabetically : SELECT title FROM movies ORDER BY title ASC LIMIT 5;
List the next five Pixar movies sorted alphabetically : SELECT title FROM movies ORDER BY title ASC LIMIT 5 OFFSET 5;

Exercice 5:
List all the Canadian cities and their populations : SELECT city,population FROM north_american_cities WHERE country = "Canada" ;
Order all the cities in the United States by their latitude from north to south : SELECT city FROM north_american_cities WHERE country = "United States" ORDER BY latitude DESC;
List all the cities west of Chicago, ordered from west to east : SELECT city FROM north_american_cities WHERE longitude < (SELECT longitude FROM north_american_cities WHERE city = "Chicago") ORDER BY longitude ASC;
List the two largest cities in Mexico (by population) : SELECT city FROM north_american_cities WHERE country = "Mexico" ORDER BY population DESC LIMIT 2;
List the third and fourth largest cities (by population) in the United States and their population : SELECT city,population FROM north_american_cities WHERE country = "United States" ORDER BY population DESC LIMIT 2 OFFSET 2;

Exercice 6 :
Find the domestic and international sales for each movie : SELECT title,domestic_sales,international_sales FROM movies INNER JOIN boxoffice ON movies.id = boxoffice.movie_id;
Show the sales numbers for each movie that did better internationally rather than domestically : SELECT title,international_sales,domestic_sales FROM movies INNER JOIN boxoffice ON movies.id = boxoffice.movie_id WHERE international_sales > domestic_sales;
List all the movies by their ratings in descending order : SELECT title FROM movies INNER JOIN boxoffice ON movies.id = boxoffice.movie_id ORDER BY rating DESC;