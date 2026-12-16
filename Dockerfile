FROM odoo:18.0

USER root
# Ensure Arabic TrueType fonts are available for wkhtmltopdf QWeb PDF rendering
RUN apt-get update \
    && apt-get install -y --no-install-recommends fonts-dejavu-core fonts-hosny-amiri \
    && fc-cache -fv \
    && rm -rf /var/lib/apt/lists/*
USER odoo
