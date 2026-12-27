from odoo import fields, models


class FideliteMouvement(models.Model):
    _name = 'isg.fidelite.mouvement'
    _description = 'Mouvement de points de fidélité'
    _rec_name = 'motif'
    _order = 'date desc, id desc'

    partner_id = fields.Many2one('res.partner', string='Client', required=True, ondelete='cascade')
    order_id = fields.Many2one('sale.order', string='Commande', ondelete='set null')
    points = fields.Integer(required=True)
    motif = fields.Char(required=True)
    date = fields.Datetime(default=fields.Datetime.now)
