from pyspark.sql import SparkSession

# 1. Créer la session Spark
spark = SparkSession.builder \
    .appName("LectureCSV_SQL") \
    .getOrCreate()

# 2. Lire un fichier CSV
df = spark.read.csv("personnes.csv", header=True, inferSchema=True)

# 3. Créer une vue temporaire SQL
df.createOrReplaceTempView("personnes")

print("Données du fichier CSV :")
spark.sql("SELECT * FROM personnes").show()

# 4. Filtrer les personnes vivant à Paris
print("Personnes vivant à Paris :")
df_paris = spark.sql("""
    SELECT *
    FROM personnes
    WHERE Ville = 'Paris'
""")
df_paris.show()

# 5. Calculer l'âge moyen par ville
print("Âge moyen par ville :")
df_age_moyen = spark.sql("""
    SELECT Ville, AVG(Age) AS age_moyen
    FROM personnes
    GROUP BY Ville
""")
df_age_moyen.show()

# 6. Sauvegarder le résultat dans un fichier CSV
df_age_moyen.write.csv("resultat_age_moyen", header=True, mode="overwrite")

# 7. Arrêter la session Spark
spark.stop()
