from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
import app.models as models
from app import schemas


router = APIRouter(
    prefix="/estudantes",
    tags=["Estudantes"]
)


@router.get("/", response_model=list[schemas.EstudanteResponse])
def listar_estudantes(db: Session = Depends(get_db)):
    estudantes = db.query(models.Estudante).all()
    return estudantes


@router.post("/", response_model=schemas.EstudanteResponse)
def criar_estudante(estudante: schemas.EstudanteCreate, db: Session = Depends(get_db)):
    
    novo_estudante = models.Estudante(
        nome=estudante.nome,
        idade=estudante.idade
    )

    db.add(novo_estudante)
    db.commit()
    db.refresh(novo_estudante)

    return novo_estudante


@router.get("/{id}", response_model=schemas.EstudanteResponse)
def buscar_estudante(id: int, db: Session = Depends(get_db)):
    
    estudante = db.query(models.Estudante).filter(models.Estudante.id == id).first()

    if estudante is None:
        raise HTTPException(status_code=404, detail="Estudante não encontrado")

    return estudante


@router.put("/{id}", response_model=schemas.EstudanteResponse)
def atualizar_estudante(
    id: int,
    estudante: schemas.EstudanteCreate,
    db: Session = Depends(get_db)
):

    estudante_db = db.query(models.Estudante).filter(models.Estudante.id == id).first()

    if estudante_db is None:
        raise HTTPException(status_code=404, detail="Estudante não encontrado")

    estudante_db.nome = estudante.nome
    estudante_db.idade = estudante.idade

    db.commit()
    db.refresh(estudante_db)

    return estudante_db


@router.delete("/{id}")
def deletar_estudante(id: int, db: Session = Depends(get_db)):

    estudante = db.query(models.Estudante).filter(models.Estudante.id == id).first()

    if estudante is None:
        raise HTTPException(status_code=404, detail="Estudante não encontrado")

    db.delete(estudante)
    db.commit()

    return {"mensagem": "Estudante removido"}