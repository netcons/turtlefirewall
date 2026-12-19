#!/usr/bin/perl

#======================================================================
# Turtle Firewall webmin module
#
# Copyright (c) 2001-2026 Andrea Frigido <andrea@frisoft.it>
# You may distribute under the terms of either the GNU General Public
# License
#======================================================================

require './turtlefirewall-lib.pl';

@output = ();
foreach my $l (qx{/usr/sbin/turtlefirewall --start 2>&1}) {
	push @output, $fw->_clean($l);
}

&ui_print_header( "$icons{ICON}{IMAGE} v ".$fw->Version(), $text{'title'}, "" );

print "<table border=0 width=100%><tr><td>";
print "<pre>\n";
print @output;
print "</pre>";
print "</td></tr></table>";

&ui_print_footer('index.cgi',$text{'index'});
