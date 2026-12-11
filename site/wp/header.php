<?php
/** Site header: the design's top bar and menu (parts/nav.html). */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
?><!DOCTYPE html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1">
<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
<?php echo lm_nav(); // phpcs:ignore WordPress.Security.EscapeOutput -- theme's own markup ?>
<main id="main">
