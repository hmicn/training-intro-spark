from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# 1. Créer la session Spark
spark = SparkSession.builder \
    .appName("LectureCSV") \
    .getOrCreate()

# 2. Lire un fichier CSV
# Suppose que le fichier "personnes.csv" existe avec les colonnes : Nom,Age,Ville
df = spark.read.csv("personnes.csv", header=True, inferSchema=True)

print("Données du fichier CSV :")
df.show()

# 3. Filtrer les personnes vivant à Paris
print("Personnes vivant à Paris :")
df_paris = df.filter(col("Ville") == "Paris")
df_paris.show()

# 4. Calculer l'âge moyen par ville
print("Âge moyen par ville :")
df_age_moyen = df.groupBy("Ville").avg("Age")
df_age_moyen.show()

# 5. Sauvegarder le résultat dans un nouveau fichier CSV
df_age_moyen.write.csv("resultat_age_moyen", header=True, mode="overwrite")

# 6. Arrêter la session Spark
spark.stop()
