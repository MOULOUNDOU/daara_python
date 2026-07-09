from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from app.extension import db

from app.models.progression import Progression
from app.models.talibe import Talibe

from app.forms.progression import ProgressionForm

from app.exceptions import (
    ProgressionIntrouvableException
)

from app.utils.csv_exporter import exporter_csv


bp_progressions = Blueprint(
    "progressions",
    __name__,
    url_prefix="/progressions"
)


@bp_progressions.route("/")
def lister():

    q = request.args.get("q", "").strip()

    query = Progression.query

    if q:

        query = query.join(Talibe).filter(

            Talibe.nom.ilike(f"%{q}%") |

            Talibe.prenom.ilike(f"%{q}%")

        )

    progressions = query.order_by(

        Progression.date_evaluation.desc()

    ).all()

    return render_template(

        "progressions/liste.html",

        progressions=progressions,

        q=q

    )


@bp_progressions.route(
    "/nouveau",
    methods=["GET", "POST"]
)
def creer():

    form = ProgressionForm()

    form.talibe_matricule.choices = [

        (

            t.matricule,

            f"{t.prenom} {t.nom}"

        )

        for t in Talibe.query.order_by(

            Talibe.nom

        ).all()

    ]

    if form.validate_on_submit():

        progression = Progression(

            sourate=form.sourate.data,

            nombre_versets=form.nombre_versets.data,

            date_evaluation=form.date_evaluation.data,

            observations=form.observations.data,

            talibe_matricule=form.talibe_matricule.data

        )

        db.session.add(progression)

        db.session.commit()

        flash(

            "Progression enregistrée.",

            "success"

        )

        return redirect(

            url_for("progressions.lister")

        )

    return render_template(

        "progressions/formulaire.html",

        form=form,

        progression=None

    )


@bp_progressions.route(
    "/<int:id>/modifier",
    methods=["GET", "POST"]
)
def modifier(id):

    progression = db.session.get(
        Progression,
        id
    )

    if not progression:

        raise ProgressionIntrouvableException(id)

    form = ProgressionForm(obj=progression)

    form.talibe_matricule.choices = [

        (

            t.matricule,

            f"{t.prenom} {t.nom}"

        )

        for t in Talibe.query.order_by(

            Talibe.nom

        ).all()

    ]

    if form.validate_on_submit():

        progression.sourate = form.sourate.data

        progression.nombre_versets = form.nombre_versets.data

        progression.date_evaluation = form.date_evaluation.data

        progression.observations = form.observations.data

        progression.talibe_matricule = form.talibe_matricule.data

        db.session.commit()

        flash(

            "Progression modifiée.",

            "success"

        )

        return redirect(

            url_for("progressions.lister")

        )

    return render_template(

        "progressions/formulaire.html",

        form=form,

        progression=progression

    )


@bp_progressions.route(
    "/<int:id>/supprimer",
    methods=["POST"]
)
def supprimer(id):

    progression = db.session.get(
        Progression,
        id
    )

    if not progression:

        raise ProgressionIntrouvableException(id)

    db.session.delete(progression)

    db.session.commit()

    flash(

        "Progression supprimée.",

        "success"

    )

    return redirect(

        url_for("progressions.lister")

    )


@bp_progressions.route("/export")
def exporter():

    progressions = Progression.query.order_by(

        Progression.date_evaluation.desc()

    ).all()

    lignes = []

    for p in progressions:

        lignes.append([

            p.id,

            p.talibe.prenom + " " + p.talibe.nom,

            p.sourate,

            p.nombre_versets,

            p.date_evaluation,

            p.observations

        ])

    return exporter_csv(

        "progressions.csv",

        [

            "ID",

            "Talibé",

            "Sourate",

            "Versets",

            "Date",

            "Observations"

        ],

        lignes

    )