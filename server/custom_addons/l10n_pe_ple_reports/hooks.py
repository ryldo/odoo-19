###############################################################################
#
#    Copyright (C) 2019-TODAY OPeru.
#    Author      :  Grupo Odoo S.A.C. (<http://www.operu.pe>)
#
#    This program is copyright property of the author mentioned above.
#    You can`t redistribute it and/or modify it.
#
###############################################################################

from odoo import SUPERUSER_ID, api


def _compute_cuo_sequence(env):
    """This hook is assign the CUO number to the journal items from peruvian companies."""
    company_ids = (
        env["res.company"].search([]).filtered(lambda r: r.country_id.code == "PE")
    )
    # Compute CUO number in journal items
    for move in env["account.move"].search(
        [("state", "=", "posted"), ("company_id", "in", company_ids.ids)]
    ):
        try:
            move.sudo().compute_cuo_sequence()
            env.cr.commit()
        except Exception:
            continue


def post_init_hook(env):
    _compute_cuo_sequence(env)
