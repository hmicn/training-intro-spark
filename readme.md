# Apache Spark

## Qu’est-ce que Spark ?

- **Apache Spark** est un moteur de traitement de données **distribué**.  
- Créé à l’Université de Berkeley (2010), devenu un projet **open source** de la fondation Apache.  
- Conçu pour traiter des **volumes massifs de données (Big Data)** qui dépassent la mémoire d’une seule machine.  

## Pourquoi utiliser Spark ?
- **Scalabilité** : fonctionne en **mode local** ou sur un **cluster** de centaines de machines.  
- **Performance** : jusqu’à **100x plus rapide** que Hadoop MapReduce grâce au traitement **in-memory**.  
- **Polyvalence** : supporte SQL, DataFrames, streaming, machine learning et graphes.  
- **Écosystème riche** : intégration avec Hadoop, Hive, Kafka, Cassandra, Kubernetes, AWS, Azure, GCP…  

## Exemples

Déjà, l'utilisation se fait par `pyspark`, de la même manière que `pandas`. Alors que `pandas` charge tout le fichier en mémoire RAM et ne peut traiter les fichiers que sur 1 seule machine, Spark peut couper une requête (avec Spark Core) et l'envoyer à des machines différentes (cluster Spark). Il ne charge pas tout en mémoire RAM, donc il peut traiter des To de données sur les disques durs, même si les machines n'ont que quelques Go de RAM.

- exo1.py : en utilisant des fonctions Spark
- exo2.py : en utilisant des requêtes SQL

Lorsque le script Python se lance, un cluster Spark se lance aussi en arripère plan. Il est donc important d'avoir Java pour que le cluster puisse le lancer.

```
java --version
```

```
pip install pyspark
```

## De quoi est composé un cluster Spark ? Comme mon code s'exécute ?

### 1. Spark Core

Spark est composé de plusieurs composant, d'abord, c'est noyau (Spark Core) qui le lit le code à exécuter : Cœur du moteur Spark.

Fournit les fonctionnalités de base :
- gestion de la mémoire distribuée (RDDs – Resilient Distributed Datasets),
- planification et exécution des tâches,
- communication entre les nœuds du cluster.

### 2. Spark SQL

Permet d'exécuter des requetes SQL sur des données structurées du type CSV, Parquet etc. (ne fonctionne pas sur des données pas structuées comme du texte, des images, des vidéos etc.).

- 2 manières de faire une requete :
1. API DataFrame : `df.groupBy("Ville").avg("Age")`
2. SQL : `SELECT Ville, AVG(Age) FROM personnes GROUP BY Ville;`

### 3. Catalyst

Afin d'être optimal, les requetes passent par un autre composant appelé `Catalyst` : c'est un optimisateur de requetes. Il transforme la requete en arbre de calcul (appelé aussi un graph DAG) et y applique des théories mathématiques pour l'optimiser. Il obtient une liste de mini-requetes (appelées Task) à exécuter les unes à la suite des autres sur le custer Spark.

### 4. Cluster Manager

Une fois que Catalyst a produit le graph des tâches (DAG des Task), celui-ci est envoyé au Cluster Manager pour l'exécution. Un cluster peut être composé que d'une seule machine (par exemple celle de dev) ou de plusieurs machines. Le cluster manager gère les ressources machines (RAM, CPU, etc.) pour exécuter les taches.