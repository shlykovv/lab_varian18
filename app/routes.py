from flask import Blueprint, current_app, render_template, request, session

from app.services.captcha import generate_captcha
from app.services.image_processor import process_image
from app.services.plot_builder import create_color_distribution_plot
from app.utils.files import is_allowed_file, save_uploaded_file


main_bp = Blueprint("main", __name__)


@main_bp.route("/", methods=["GET", "POST"])
def index():
    context = {
        "error": None,
        "source_image": None,
        "result_image": None,
        "source_plot": None,
        "result_plot": None,
    }

    if request.method == "GET":
        captcha_question, captcha_answer = generate_captcha()
        session["captcha_answer"] = captcha_answer

        context["captcha_question"] = captcha_question

        return render_template("index.html", **context)

    file = request.files.get("image")
    function_name = request.form.get("function_name")
    direction = request.form.get("direction")
    period_raw = request.form.get("period")
    captcha_raw = request.form.get("captcha")
    user_text = request.form.get("user_text")
    user_date = request.form.get("user_date")

    error = validate_form(
        file=file,
        function_name=function_name,
        direction=direction,
        period_raw=period_raw,
        captcha_raw=captcha_raw,
    )

    if error:
        context["error"] = error
    else:
        period = float(period_raw)

        source_filename = save_uploaded_file(
            file=file,
            upload_folder=current_app.config["UPLOAD_FOLDER"],
        )

        result_filename = process_image(
            source_filename=source_filename,
            upload_folder=current_app.config["UPLOAD_FOLDER"],
            result_folder=current_app.config["RESULT_FOLDER"],
            function_name=function_name,
            direction=direction,
            period=period,
            user_text=user_text,
            user_date=user_date,
        )

        source_plot = create_color_distribution_plot(
            image_filename=source_filename,
            image_folder=current_app.config["UPLOAD_FOLDER"],
            plot_folder=current_app.config["PLOT_FOLDER"],
            title="Распределение цветов исходного изображения",
        )

        result_plot = create_color_distribution_plot(
            image_filename=result_filename,
            image_folder=current_app.config["RESULT_FOLDER"],
            plot_folder=current_app.config["PLOT_FOLDER"],
            title="Распределение цветов обработанного изображения",
        )

        context.update(
            {
                "source_image": f"uploads/{source_filename}",
                "result_image": f"results/{result_filename}",
                "source_plot": f"plots/{source_plot}",
                "result_plot": f"plots/{result_plot}",
            }
        )

    captcha_question, captcha_answer = generate_captcha()
    session["captcha_answer"] = captcha_answer
    context["captcha_question"] = captcha_question

    return render_template("index.html", **context)


def validate_form(
    file,
    function_name: str | None,
    direction: str | None,
    period_raw: str | None,
    captcha_raw: str | None,
) -> str | None:
    try:
        user_captcha_answer = int(captcha_raw)
    except (TypeError, ValueError):
        user_captcha_answer = None

    if user_captcha_answer != session.get("captcha_answer"):
        return "Капча решена неверно."

    if not file or file.filename == "":
        return "Файл не выбран."

    if not is_allowed_file(
        filename=file.filename,
        allowed_extensions=current_app.config["ALLOWED_EXTENSIONS"],
    ):
        return "Недопустимый формат файла. Используй png, jpg, jpeg или webp."

    if function_name not in {"sin", "cos"}:
        return "Выбери функцию sin или cos."

    if direction not in {"horizontal", "vertical"}:
        return "Выбери направление обработки."

    try:
        period = float(period_raw)
    except (TypeError, ValueError):
        return "Период должен быть числом."

    if period <= 0:
        return "Период должен быть положительным числом."

    return None