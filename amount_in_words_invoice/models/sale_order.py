# -*- coding: utf-8 -*-
###################################################################################
#
#    Cybrosys Technologies Pvt. Ltd.
#
#    Copyright (C) 2023-TODAY Cybrosys Technologies (<https://www.cybrosys.com>).
#    Author: Cybrosys Technologies (<https://www.cybrosys.com>)
#
#    This program is free software: you can modify
#    it under the terms of the GNU Affero General Public License (AGPL v3) as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU Affero General Public License for more details.
#
#    You should have received a copy of the GNU Affero General Public License
#    along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
###################################################################################
from odoo import fields, models


class SaleOrder(models.Model):
    """
        Inherited the Sale Order model to add amount in words on sale order form view.

        Methods:
            _compute_number_to_words(self):
                Function to convert the sale order subtotal amount to words.
    """
    _inherit = 'sale.order'

    number_to_words = fields.Char(string="Amount in Words (Total) :",
                                  compute='_compute_number_to_words',
                                  help="To showing total amount in words")

    #def _compute_number_to_words(self):
     #   """Compute the amount to words in Sale Order"""
      #  for rec in self:
       #     rec.number_to_words = rec.currency_id.amount_to_text(
        #        rec.amount_total)

    #def _compute_number_to_words(self):
     #   """Compute the amount to words in Sale Order without 'And'"""
      #  for rec in self:
        #    # Get the standard amount in words
       #     words = rec.currency_id.amount_to_text(rec.amount_total)
         #   # Remove 'And' (case-insensitive) and normalize spaces
          #  words = words.replace(' And ', ' ').replace(' and ', ' ')
         #   rec.number_to_words = words

    def _compute_number_to_words(self):
        """Compute amount in words with exactly one 'And' before cents"""
        for rec in self:
            if rec.currency_id and rec.amount_total:
                # Get standard amount in words
                words = rec.currency_id.amount_to_text(rec.amount_total)

                # First remove all 'And's (case insensitive)
                clean_words = words.replace(' And ', ' ').replace(' and ', ' ')

                # Find where to insert the single 'And' before cents
                if 'Dollars' in clean_words:
                    dollar_part, cent_part = clean_words.split('Dollars', 1)
                    dollar_part = dollar_part.strip()
                    cent_part = cent_part.strip()

                    # Reconstruct with single 'And' before cents
                    words = f"{dollar_part} Dollars And {cent_part}"
                elif 'Dollar' in clean_words:  # Handle singular case
                    dollar_part, cent_part = clean_words.split('Dollar', 1)
                    dollar_part = dollar_part.strip()
                    cent_part = cent_part.strip()
                    words = f"{dollar_part} Dollar And {cent_part}"

                # Capitalize first letter and clean spaces
                words = words[0].upper() + words[1:].strip()
                rec.number_to_words = words
            else:
                rec.number_to_words = ''