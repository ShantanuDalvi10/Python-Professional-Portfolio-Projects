from flask import render_template,redirect,url_for,request,Blueprint,flash
from PIL import Image,UnidentifiedImageError
from services.color_service import extract_top_colors

color = Blueprint("color",__name__)

@color.route("/",methods=["GET","POST"])
def home():
    colors=[]
    if request.method == "POST":
        image = request.files.get("image")
        if image is None:
            flash("Upload the image.","error")
            return redirect(url_for("color.home"))
        if image.filename == "":
            flash("Enter the filename.","error")
            return redirect(url_for("color.home"))
        elif not image.filename.lower().endswith((".jpg",".png",".jpeg")):
            flash("upload valid file.","error")
            return redirect(url_for("color.home"))
        try:
            img = Image.open(image)
            img.verify()
        except UnidentifiedImageError:
             flash("Invalid file type.","error")
             return redirect(url_for("color.home"))
        except OSError:
            flash("OSError is occurring.","error")
            return redirect(url_for("color.home"))
        image.seek(0)
        image = Image.open(image)
        try:
            colors = extract_top_colors(image=image)
        except Exception as e:
            print("Problem in extracting colors",e)
            flash("Unable to extract colour","error")
            return redirect(url_for("color.home"))

    return render_template("index.html",colors=colors)