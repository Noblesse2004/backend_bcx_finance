import logging
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.database.session import AsyncSessionLocal
from app.models.category import AccountingCategory

logger = logging.getLogger("bcx_finance.seeder")

SYSCOHADA_CATEGORIES = [
    # --- RECETTES (INCOME) ---
    {"code": "701", "nom": "Ventes de marchandises", "type": "income"},
    {"code": "702", "nom": "Ventes de produits finis", "type": "income"},
    {"code": "706", "nom": "Services vendus", "type": "income"},
    {"code": "77", "nom": "Revenus financiers (intérêts)", "type": "income"},
    {"code": "84", "nom": "Subventions d'exploitation", "type": "income"},
    
    # --- DÉPENSES (EXPENSE) ---
    {"code": "601", "nom": "Achats de marchandises", "type": "expense"},
    {"code": "602", "nom": "Achats de matières premières", "type": "expense"},
    {"code": "605", "nom": "Autres achats (Eau, Électricité, Fournitures)", "type": "expense"},
    {"code": "61", "nom": "Transports", "type": "expense"},
    {"code": "62", "nom": "Services extérieurs (Loyer, Entretien, Publicité)", "type": "expense"},
    {"code": "63", "nom": "Frais financiers (Agios, Frais bancaires)", "type": "expense"},
    {"code": "64", "nom": "Impôts et taxes", "type": "expense"},
    {"code": "66", "nom": "Charges de personnel (Salaires)", "type": "expense"},
]


async def seed_syscohada_categories():
    """Insère les catégories SYSCOHADA par défaut si la table est vide."""
    async with AsyncSessionLocal() as session:
        try:
            # Vérifier si des catégories existent déjà
            result = await session.execute(select(AccountingCategory).limit(1))
            existing = result.scalar_one_or_none()

            if existing is None:
                logger.info("Initialisation des catégories SYSCOHADA de base...")
                for cat_data in SYSCOHADA_CATEGORIES:
                    category = AccountingCategory(
                        code=cat_data["code"],
                        nom=cat_data["nom"],
                        type=cat_data["type"]
                    )
                    session.add(category)
                await session.commit()
                logger.info("Catégories SYSCOHADA insérées avec succès.")
            else:
                logger.info("Catégories SYSCOHADA déjà présentes, seed ignoré.")
        except Exception as e:
            logger.error(f"Erreur lors du seeding des catégories : {e}")
            await session.rollback()
