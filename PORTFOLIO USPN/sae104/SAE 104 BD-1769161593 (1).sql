CREATE TABLE IF NOT EXISTS "Region" (
	"code_region" varchar(10) NOT NULL UNIQUE,
	"nom_region" varchar(100) NOT NULL,
	PRIMARY KEY ("code_region")
);

CREATE TABLE IF NOT EXISTS "Departement" (
	"code_departement" varchar(10) NOT NULL UNIQUE,
	"nom_departement" varchar(100) NOT NULL,
	"region" varchar(255) NOT NULL,
	PRIMARY KEY ("code_departement")
);

CREATE TABLE IF NOT EXISTS "Commune" (
	"code_commune" varchar(10) NOT NULL UNIQUE,
	"nom_commune" varchar(100) NOT NULL,
	"departement" varchar(255) NOT NULL,
	PRIMARY KEY ("code_commune")
);

CREATE TABLE IF NOT EXISTS "Site" (
	"idSite" varchar(10) NOT NULL UNIQUE,
	"nom_site" varchar(100) NOT NULL,
	"DateDeclaration" date NOT NULL,
	"TypeEau" varchar(100) NOT NULL,
	"Longitude" numeric(100) NOT NULL,
	"Latitude" numeric(100) NOT NULL,
	"CodeCommune" varchar(10) NOT NULL,
	PRIMARY KEY ("idSite")
);

CREATE TABLE IF NOT EXISTS "Evenement" (
	"IdEvenement" serial NOT NULL UNIQUE,
	"evenement" varchar(255) NOT NULL,
	"debut" date NOT NULL,
	"fin" date NOT NULL,
	"mesure" varchar(255) NOT NULL,
	"IdSite" varchar(50) NOT NULL,
	PRIMARY KEY ("IdEvenement")
);

CREATE TABLE IF NOT EXISTS "Analyse" (
	"IdAnalyse" serial NOT NULL UNIQUE,
	"DatePrelevement" date NOT NULL,
	"enterocoques" bigint NOT NULL,
	"escherichia" bigint NOT NULL,
	"IdSite" varchar(50) NOT NULL,
	PRIMARY KEY ("IdAnalyse")
);


ALTER TABLE "Departement" ADD CONSTRAINT "Departement_fk2" FOREIGN KEY ("region") REFERENCES "Region"("code_region");
ALTER TABLE "Commune" ADD CONSTRAINT "Commune_fk2" FOREIGN KEY ("departement") REFERENCES "Departement"("code_departement");
ALTER TABLE "Site" ADD CONSTRAINT "Site_fk6" FOREIGN KEY ("CodeCommune") REFERENCES "Commune"("code_commune");
ALTER TABLE "Evenement" ADD CONSTRAINT "Evenement_fk5" FOREIGN KEY ("IdSite") REFERENCES "Site"("idSite");
ALTER TABLE "Analyse" ADD CONSTRAINT "Analyse_fk4" FOREIGN KEY ("IdSite") REFERENCES "Site"("idSite");